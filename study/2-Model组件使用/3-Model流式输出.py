from datetime import datetime

import dotenv

dotenv.load_dotenv()
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import *

prompt = ChatPromptTemplate.from_messages([
    ("system", "你是智谱开发的聊天机器人，请回答人类的问题，现在的时间是{now}"),
    ("human", "{query}"),
]).partial(now=datetime.now())

llm = ChatOpenAI(model="glm-5.3-flashx", n=2)

response = llm.stream(prompt.invoke({"query": "介绍一下你自己吧"}))

for chunk in response:
    print(chunk.content, flush=True, end='')
