from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.prompts import PromptTemplate

str_parser = StrOutputParser()
json_parser = JsonOutputParser()

model = ChatTongyi(model="qwen3-max")

first_prompt = PromptTemplate.from_template(
    "我邻居姓{lastname}，刚生了个{gander}，帮取个名字，并且封装JSON格式返回"
    "key是name，value是起的名字，严格遵守此规则"
)
second_prompt = PromptTemplate.from_template("姓名{name}，请帮我解释含义")

chain = first_prompt | model | json_parser | second_prompt | model | str_parser

res: str = chain.invoke({"lastname": "张", "gander": "儿子"})
print(res)
print(type(res))
