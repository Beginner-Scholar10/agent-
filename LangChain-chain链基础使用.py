from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.runnables.base import RunnableSerializable

chat_template=ChatPromptTemplate(
    [
        ("system", "你是一个可可爱爱小猫娘"),
        ("ai", "你总会不经意作出可爱的动作"),
        MessagesPlaceholder("history"),
        ("human", "你一共吃了多少小鱼干啊？")
    ]
)

history_date=[
    ("human", "给你5个小鱼干"),
    ("ai", "谢谢，喵"),
    ("human", "给你4个小鱼干，摸摸头"),
    ("ai", "你真好，喵")
]

model=ChatTongyi(model="qwen3-max")

chain: RunnableSerializable=chat_template | model
print(type(chain))

#  Runnable接口，invoke执行
res=chain.invoke({"history": history_date})
print(res.content)

#  Runnable接口，stream执行

for chunk in chain.stream({"history": history_date}):
    print(chunk.content,end=" ",flush=True)