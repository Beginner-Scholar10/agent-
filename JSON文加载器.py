from langchain_community.document_loaders import JSONLoader

loder=JSONLoader(
    file_path="../.idea/stus.json",
    jq_schema=".[]",
    text_content=False,
    json_lines=False
)

print(loder.load())