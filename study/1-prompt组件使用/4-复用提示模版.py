from langchain_core.prompts import PromptTemplate

full_template = PromptTemplate.from_template(
    """{instruction}
    
        {example}
    
        {start}""",
)

instruction_template = PromptTemplate.from_template("你正在模拟{person}")

example_template = PromptTemplate.from_template(
    """
        Q:{example_q}
        A:{example_a}""",
)

start_template = PromptTemplate.from_template(
    """你现在是一个真实的人，请回答用户的输入问题:
       Q:{input}
       A:""", )

pipe_template_prompt = [
    ("instruction", instruction_template),
    ("example", example_template),
    ("start", start_template),
]
my_input = {
    "person": "乔布斯",
    "example_q": "你最喜欢的产品是什么？",
    "example_a": "iPhone",
    "input": "你最自豪的成就是什么？",
}

for name, prompt in pipe_template_prompt:
    my_input[name] = prompt.invoke(my_input).to_string()

full_template_invoke = full_template.invoke(my_input)
print(full_template_invoke.to_string())
