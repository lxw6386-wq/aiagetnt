from idlelib import history

import dotenv

dotenv.load_dotenv()
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_classic.memory import ConversationBufferWindowMemory
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from operator import itemgetter

chat_prompt = ChatPromptTemplate.from_messages([
    ("你是聊天机器人，请根据上下文回答用户问题"),
    MessagesPlaceholder("history"),
    ("human", "{query}"),
])
memory_buffer = ConversationBufferWindowMemory(
    k=2,
    return_messages=True,
    input_key="query",
)

memory_variables = memory_buffer.load_memory_variables({})

chat_openai = ChatOpenAI(model="glm-5.3-flashx")

chain = (
    RunnablePassthrough.assign(
        history=RunnableLambda(memory_buffer.load_memory_variables) |
                itemgetter("history"),
    ) | chat_prompt | chat_openai | StrOutputParser()
)

while True:
    query = input("query")
    if query == "q":
        exit(0)

    chain_input = {"query": query, "language": "python"}
    chain_stream = chain.stream(chain_input)

    output = ""
    for chunk in chain_stream:
        output += chunk
        print(chunk, flush=True, end='')
    memory_buffer.save_context(chain_input, {"output": output})
    print()
    print("history", memory_buffer.load_memory_variables({}))
