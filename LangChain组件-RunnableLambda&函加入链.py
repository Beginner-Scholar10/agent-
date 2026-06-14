from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.prompts import PromptTemplate

str_parser = StrOutputParser()
my_func=RunnableLambda(lambda ai_msg: {"name": ai_msg.content})
model = ChatTongyi(model="qwen3-max")

first_prompt = PromptTemplate.from_template(
    "我邻居姓{lastname}，刚生了个{gander}，帮取个名字，只说名字，不要额外信息"
)

second_prompt = PromptTemplate.from_template("姓名{name}，请帮我解释含义")

chain = first_prompt | model | my_func | second_prompt | model | str_parser

res: str = chain.invoke({"lastname": "张", "gander": "儿子"})
print(res)
print(type(res))
