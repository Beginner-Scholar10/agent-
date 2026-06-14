from langchain_community.document_loaders.csv_loader import CSVLoader

loader = CSVLoader(file_path="../.idea/str", csv_args={"delimiter": ",", "quotechar": '"'}, encoding="utf-8")
#  data = loader.load()
#  print(data)
#  流试输出
for c in loader.lazy_load():
    print(c)