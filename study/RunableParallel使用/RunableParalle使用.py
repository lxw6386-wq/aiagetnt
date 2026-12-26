import dotenv

dotenv.load_dotenv()
from langchain_core.runnables import RunnableParallel

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

joke_prompt = ChatPromptTemplate.from_template("请讲一个关于{subject}的笑话")
poem_prompt = ChatPromptTemplate.from_template("请写一首关于{subject}的诗词")

llm = ChatOpenAI(model="glm-5.3-flashx")

parser = StrOutputParser()

joke_llm_parser = joke_prompt | llm | parser
poem_llm_parser = poem_prompt | llm | parser

chain_parallel = RunnableParallel({
    "joke": joke_llm_parser,
    "poem": poem_llm_parser,
})

parallel = RunnableParallel(joke=joke_llm_parser, poem=poem_llm_parser)

resp = parallel.invoke({"subject": "生活"})
print(resp)
