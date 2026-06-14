from langchain_community.document_loaders import PyPDFLoader

loader=PyPDFLoader(
    file_path="../.idea/pdf2.pdf",  #路径
    mode='single',  #读取模式，按页面划分不同Document选page(默认)，单个Document选single
    password="itheima",  #  密码
)
i=0
for doc in loader.load():
    i +=1
    print(doc)
    print("="*20, i)

