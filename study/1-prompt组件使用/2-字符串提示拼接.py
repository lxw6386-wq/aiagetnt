from langchain_core.prompts import PromptTemplate

prompt_template = (
    PromptTemplate.from_template(
        "请讲一个另人开心，关于{subject}的笑话" + "让大家开心下" + "\n使用{language}语言",
    )
)
print(prompt_template.invoke({"subject": "程序员", "language": "英文"}).to_string())
