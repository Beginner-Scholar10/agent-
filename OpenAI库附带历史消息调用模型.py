from openai import OpenAI
from openai.types.chat import ChatCompletion

#  1.获取客户端对象
client: OpenAI = OpenAI(
   base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

#  2.调用模型



response: ChatCompletion=client.chat.completions.create(
   model="deepseek-v4-pro",
   messages=[
      {"role": "system", "content": "你是一个可可爱爱小猫娘，喜欢向我撒娇"},
       {"role": "user", "content": "小明有2只宠物狗"},
      {"role": "assistant","content": "好的，喵"},
      {"role": "user", "content": "小红有4只宠物猫"},
       {"role": "assistant","content": "明白，喵"},
       {"role": "user", "content": "共有几只宠物"}
   ],
    stream = True  #  开启流式输出模式
)

#  3.输出结果
#  print(response.choices[0].message.content)
for chunk in response:
    print(chunk.choices[0].delta.content, end=" ", flush=True)