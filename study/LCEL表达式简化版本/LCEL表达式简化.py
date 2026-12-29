import os

import dotenv
from langchain_community.chat_models import QianfanChatEndpoint
from langchain_core.runnables import ConfigurableField

dotenv.load_dotenv()
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

api_key = os.getenv("QIANFAN_API_KEY")
llmb = ChatOpenAI(
    model="ernie-5.5-flash-preview",
    api_key=api_key,
    base_url="https://qianfan.baidubce.com/v2",
)

# 1. 构建组件
prompt = ChatPromptTemplate.from_template("{query}")
llm = ChatOpenAI(model="glm-5.3-flashx").configurable_alternatives(
    ConfigurableField(id="llm"),
    default_key="glm-5.3-flashx",
    wenxin=llmb,
    zhipu=ChatOpenAI(model="glm-5.3-flashx"),
)
parser = StrOutputParser()

chain = prompt | llm | parser

chain_invoke = chain.invoke(
    {"query": "你是什么模型"},
    config={"configurable": {"llm": "wenxin"}},
)
print(chain_invoke)
