from langchain_core.prompts import PromptTemplate
from langchain_community.llms.tongyi import Tongyi

prompt_template=PromptTemplate.from_template("我的邻居姓{lastname},刚生了一个{gander},帮忙起个名字")

#  变量注入 生成提示词文本

#  prompt_text=prompt_template.format(lastname="张", gander="女儿")
#  model=Tongyi(model="qwen-max")
#  res=model.invoke(input=prompt_text)
#  print(res)

#  生成链
model=Tongyi(model="qwen-max")
chain = prompt_template | model

res = chain.invoke(input={"lastname": "曹", "gander": "儿子"})
print(res)
