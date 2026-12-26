import dotenv

dotenv.load_dotenv()
from langchain_core.runnables import RunnableParallel

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
from operator import itemgetter


def retrieval(query: str) -> str:
    print("正在检索", query)
    return "你是很优秀很富有的人"


prompt = ChatPromptTemplate.from_template(
    """请根据用户的输入进行回答，可以参考对应上下文件进行生成
    <context>
    {content}
    </context>
    
    用户提问是{query}
    """,
)

llm = ChatOpenAI(model="glm-5.3-flashx")

parser = StrOutputParser()

chain = (
    {
        "content": lambda x: retrieval(x["query"]),
        "query": itemgetter("query"),
    } | prompt | llm | parser
)

msg = chain.invoke({"query": "我是谁"})
print(msg)
