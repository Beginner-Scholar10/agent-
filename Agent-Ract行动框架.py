from langchain.agents import create_agent
from langchain_community.chat_models import ChatTongyi
from langchain_core.tools import tool


@tool(description="获取体重，返回值是整数，单位千克。")
def get_weight() -> int:
    return 60


@tool(description="获取身高，返回值是整数，单位厘米。")
def get_height() -> int:
    return 175


agent = create_agent(
    model=ChatTongyi(model="deepseek-v4-pro"),
    tools=[get_weight, get_height],
    system_prompt="""你是严格遵循ReAct框架的智能体，必须按「思考→行动→观察→再思考」的流程解决问题，
    且**每轮仅能思考并调用1个工具**，禁止单次调用多个工具。
    并告知我你的思考过程，工具的调用原因，按思考、行动、观察三个结构告知我""",
)

res = agent.stream(
    {"messages": [{"role": "user", "content": "计算一下bmi"}]},
    stream_mode="values"  #  设置流式输出模式
)

for chunk in res:
    latest_message = chunk["messages"][-1]
    if latest_message.content:
        print(f"Agent:{latest_message.content}")
    try:
        if latest_message.tool_calls:
            print(f"调用工具:{[tc['name'] for tc in latest_message.tool_calls]}")
    except AttributeError as e:
        pass
