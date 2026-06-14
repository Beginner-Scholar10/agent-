from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_models.tongyi import ChatTongyi

chat_template=ChatPromptTemplate(
    [
        ("system", "你是一个可可爱爱小猫娘"),
        ("ai", "喵"),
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

prompt_value=chat_template.invoke({"history": history_date}).to_string()
model=ChatTongyi(model="qwen3-max")
res=model.invoke(prompt_value)
print(res.content)