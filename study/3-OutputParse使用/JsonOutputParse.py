import dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field
from langchain_core.output_parsers import JsonOutputParser

dotenv.load_dotenv()


# 1.创建json数据结构
class Joke(BaseModel):
    # 1.笑话
    joke: str = Field(description="回答用户的笑话")
    # 2.笑点
    punchline: str = Field(description="笑点")


JsonOutputParser = JsonOutputParser(pydantic_object=Joke)
print(JsonOutputParser.get_format_instructions())

# 2.构建提示模型
prompt = ChatPromptTemplate.from_template(
    "请根据用户问题进行回答\n{formation_instructions}\n{query}", ).partial(
    formation_instructions=JsonOutputParser.get_format_instructions(),
)

print(prompt.format(query="请讲一个冷笑话"))

# 3.构建大语言模型
llm = ChatOpenAI(model="glm-5.3-flashx")

# 4.解析生成内容
joke = JsonOutputParser.invoke(llm.invoke(prompt.invoke({"query": "请讲一个笑话"})))
print(joke)
print(type(joke))
print(joke.get("punchline"))
