from openai import OpenAI
from openai.types.chat import ChatCompletion

#  1.获取客户端对象
client: OpenAI = OpenAI(
   base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

#  2.调用模型



response: ChatCompletion=client.chat.completions.create(
   model="deepseek-v4-flash",
   messages=[
      {"role": "system", "content": "你是一个python编程专家，说话简洁干练，语言表达清晰明了"},
      {"role": "assistant","content": "我是python编程专家，有什么问题你尽管问我"},
      {"role": "user", "content": "请用python编程计算5的阶乘"}
   ]
)

#  3.输出结果
print(response.choices[0].message.content)


