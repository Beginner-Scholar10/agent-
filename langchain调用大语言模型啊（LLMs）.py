from langchain_community.llms.tongyi import Tongyi
from langchain_ollama import OllamaLLM
# 通义千问调用
###  模型实体化
#  model = Tongyi(model='qwen-max')
###  模型推理
#res = llm.invoke("你是谁")
#print(res)
#  ollama调用
#  model=OllamaLLM(model="gemma4")

#  res=model.invoke(input="你是谁")
#  print(res)

#  流式输出

model=Tongyi(model='qwen-max')

res=model.stream(input="你是何人")

for chunk in res:
    print(chunk,end=" ",flush=True)