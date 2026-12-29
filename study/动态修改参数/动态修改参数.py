from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import ConfigurableField

prompt_template = PromptTemplate.from_template(
    "讲一个关于{subject}的笑话",
).configurable_fields(
    template=ConfigurableField(id="prompt_template"),
)

print(prompt_template.template)

content = prompt_template.invoke(
    {"subject": "程序员"},
    config={"configurable": {"prompt_template": "请写一篇关于{subject}的词"}},
).to_string()
print(content)
