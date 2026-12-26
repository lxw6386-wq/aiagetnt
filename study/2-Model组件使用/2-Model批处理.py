from datetime import datetime

import dotenv

dotenv.load_dotenv()
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import *

prompt = ChatPromptTemplate.from_messages([
    ("system", "你是智谱开发的聊天机器人，请回答人类的问题，现在的时间是{now}"),
    ("human", "{query}"),
]).partial(now=datetime.now())

llm = ChatOpenAI(model="glm-5.3-flashx")

llm_batch = llm.batch([
    prompt.invoke({"query": "你好，介绍下你自己"}),
    prompt.invoke({"query": "你好，请讲一个冷笑话"}),
])
for aimessage in llm_batch:
    print(aimessage)
    print("*" * 9)
