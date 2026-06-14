from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

#  初始化模型
chat = ChatTongyi(model="qwen3-max")
#  准备消息list
#  message = [SystemMessage(content="你是一位边塞诗人"),
           #  HumanMessage(content="帮我写一首诗"),
           #  AIMessage(content="锄禾日当午，汗滴禾下土。谁知盘中餐，粒粒皆辛苦。"),
           #  HumanMessage(content="依照上一个回复的格式再写一首诗")]
#  消息的简化形式
message=[("system", "你是一位边塞诗人"),
         ("human", "帮我写一首诗"),
         ("ai", "锄禾日当午，汗滴禾下土。谁知盘中餐，粒粒皆辛苦。"),
         ("human", "依照上一个回复的格式再写一首诗")
         ]
#  流式输出
res=chat.stream(input=message)
for chunk in res:
    print(chunk.content, end=" ", flush=True)
