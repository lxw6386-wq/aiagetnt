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


# 2.定义链
class chain:
    steps: list = []

    def __init__(self, steps: list):
        self.steps = steps

    def invoke(self, input: Any) -> Any:
        for step in self.steps:
            input = step.invoke(input)
            print("步骤:", step)
            print("输出:", input)
            print("===========")
        return input


# 4. 执行链
chain = chain([prompt, llm, parser])
chain.invoke({"query", "今天的天气怎么样"})
