from openai import OpenAI
from openai.types.chat.chat_completion import ChatCompletion

client: OpenAI = OpenAI(
    base_url="http://localhost:11434/v1"
)

response: ChatCompletion = client.chat.completions.create(
    model="gemma4",
    messages=[{"role": "system", "content": "你是一个精通武器的军事专家"}, {"role": "user", "content": "我有一把毛瑟手枪，我不知道如何使用可以告诉我吗？"}],

)


print(response.choices[0].message.content)