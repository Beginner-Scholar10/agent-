from langchain_core.prompts import FewShotPromptTemplate, PromptTemplate

#  通用提示词模型
example_template = PromptTemplate.from_template("单词{word}，反义词{antonym}")
#  示例数据 list内套字典
example_date=[
    {"word": "大", "antonym": "小"},
    {"word": "上", "antonym": "下"}
]

few_short_template=FewShotPromptTemplate(
    example_prompt=example_template,
    examples=example_date,
    prefix="给出给定词的反义词，按照如下示例",
    suffix="基于示例告诉我，{input_word}的反义词是什么",
    input_variables=['input_word']
)

#  获取最终提示词
prompt_text = few_short_template.invoke(input={"input_word": "左"}).to_string()
print(prompt_text)