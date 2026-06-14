from langchain_community.embeddings import DashScopeEmbeddings
from langchain_ollama import OllamaEmbeddings

#  初始化文本嵌入模型对象，默认使用text-embedding-v1模型
embed=DashScopeEmbeddings()
#  测试
print(embed.embed_query("我喜欢你"))  #  embed_query单次转换
print(embed.embed_documents(["我喜欢你", "我稀饭你", "今晚吃什么"]))  #  embed_documents批量转换