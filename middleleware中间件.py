from langchain.agents import create_agent, AgentState
from langchain.agents.middleware import before_agent, after_agent, before_model, after_model, wrap_model_call, \
    wrap_tool_call
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.tools import tool
from langgraph.runtime import Runtime


@tool(description="查询天气,传入城市名字符串,返回天气信息字符串")
def get_weather(city: str)->str:
    return f"{city}天气：晴天"


"""
agent执行前
agent执行后
model执行前
model执行后
工具执行中
模型执行中
"""


@before_agent
def log_before_agent(state: AgentState, runtime: Runtime)->None:
    #  在agent执行前会调用这个函数并传入state和runtime这两个对象
    print(f"[before_agent]agent启动，并附带{len(state['messages'])}消息")



@after_agent
def log_after_agent(state: AgentState, runtime: Runtime)->None:
    print(f"[after_agent]agent结束，并附带{len(state['messages'])}消息")



@before_model
def log_before_model(state: AgentState, runtime: Runtime)->None:
    print(f"[before_model]模型即将调用，并附带{len(state['messages'])}消息")



@after_model
def log_after_model(state: AgentState, runtime: Runtime)->None:
    print(f"[after_model]模型调用结束，并附带{len(state['messages'])}消息")


@wrap_model_call
def model_call_hook(request, handler):
    print("模型调用了")
    return handler(request)



@wrap_tool_call
def monitor_tool(request, handler):
    print(f"工具执行：{request.tool_call['name']}")
    print(f"工具传入参数：{request.tool_call['args']}")

    return handler(request)


agent = create_agent(
    model=ChatTongyi(model="qwen3-max"),  #智能体大脑llm
    tools=[get_weather],  #
    middleware=[log_before_agent, log_after_agent, log_before_model, log_after_model, model_call_hook, monitor_tool, ]
)

res = agent.invoke({"messages": [{"role": "user", "content": "纽约今天天气如何，如何穿衣"}]})
print("*******\n", res)
