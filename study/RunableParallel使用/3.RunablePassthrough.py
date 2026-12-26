import dotenv

dotenv.load_dotenv()
from langchain_core.runnables import RunnableParallel

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
from operator import itemgetter
from langchain_core.runnables import RunnablePassthrough


def retrieval(query: str) -> str:
    print("正在检索", query)
    return "你是很优秀很富有的人"


prompt = ChatPromptTemplate.from_template(
    """请根据用户的输入进行回答，可以参考对应上下文件进行生成
    <context>
    {context}
    </context>

    用户提问是{query}
    """,
)

llm = ChatOpenAI(model="glm-5.3-flashx")

parser = StrOutputParser()

chain = (
    RunnablePassthrough.assign(
        context=lambda x: retrieval(x["query"]),
    ) | prompt | llm | parser
)

msg = chain.invoke({"query": "hi,who am I?"})
print(msg)
