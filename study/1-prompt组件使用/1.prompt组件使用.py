from datetime import datetime
from langchain_core.messages import AIMessage

from langchain_core.prompts import (
    PromptTemplate,
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    MessagesPlaceholder,
)

prompt = PromptTemplate.from_template("请讲一个关于{subject}好笑的笑话")
print(prompt.format(subject="工作"))

print(prompt.invoke({"subject": "工作"}))
prompt_invoke = prompt.invoke({"subject": "工作"})
print(prompt_invoke.to_string())
print(prompt_invoke.to_messages())
print("==" * 9)

chat_prompt_template = ChatPromptTemplate.from_messages([
    ("system", "你是智谱开发的聊天机器人🤖，请根据用户提问进行回复，当前时间为{now}"),
    MessagesPlaceholder("prehistory"),
    HumanMessagePromptTemplate.from_template("请讲一个关于{subject}的笑话"),
]).partial(now=datetime.now())

prompt_template_invoke = chat_prompt_template.invoke({
    "prehistory": [
        ("human", "我在学习"),
        AIMessage("你好，我是你的智能助手，请问有什么可以帮到您"),
    ],
    "subject": "程序员",
})
print(prompt_template_invoke)
print(prompt_template_invoke.to_string())
