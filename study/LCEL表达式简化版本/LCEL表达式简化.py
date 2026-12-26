from typing import Any

import dotenv

dotenv.load_dotenv()
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

# 1. 构建组件
prompt = ChatPromptTemplate.from_template("{query}")
llm = ChatOpenAI(model="glm-5.3-flashx")
parser = StrOutputParser()

chain = prompt | llm | parser

chain_invoke = chain.invoke({"query": "langchain在2026年还流行吗"})
print(chain_invoke)
