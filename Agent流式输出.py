from langchain.agents import create_agent
from langchain_community.chat_models import ChatTongyi
from langchain_core.tools import tool


@tool(description="股票查询")
def get_price(name: str) -> str:
    return f"股票{name}的价格是20"


@tool(description="股票信息查询")
def get_info(name: str) -> str:
    return f"股票{name}是一家A股上市公司，专注于IT职业教育"


agent = create_agent(
    model=ChatTongyi(model="qwen3-max"),
    tools=[get_price],
    system_prompt="你是一个助手，可以回答股票相关问题，请告诉我思考过程，告诉我为什么使用某个工具"
)

res = agent.stream(
    {"messages": [{"role": "user", "content": "传智教育股票价格是多少，并且介绍一下"}]},
    stream_mode="values"  #  设置流失输出模式
)

for chunk in res:
    latest_message = chunk["messages"][-1]
    if latest_message.content:
        print(f"Agent:{latest_message.content}")
    try:
        if latest_message.tool_calls:
            print(f"Calling tools:{[tc['name'] for tc in latest_message.tool_calls]}")
    except AttributeError as e:
        pass
