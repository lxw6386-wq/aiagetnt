import dotenv

dotenv.load_dotenv()
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

# 1.编排提示模版
prompt = ChatPromptTemplate.from_template("{query}")
# 2.构建大语言模型
llm = ChatOpenAI(model="glm-5.3-flashx")

StrOutputParser = StrOutputParser()
output_parser_invoke = StrOutputParser.invoke(
    llm.invoke(prompt.invoke({"query": "你好"})),
)
print(output_parser_invoke)
