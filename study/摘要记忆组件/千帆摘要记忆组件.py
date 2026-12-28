import dotenv

dotenv.load_dotenv()

from operator import itemgetter
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain_classic.memory import ConversationSummaryBufferMemory

import os
from langchain_openai import ChatOpenAI
import tiktoken
from langchain_core.messages import BaseMessage

# 先确认 Key 已加载
print(
    "Key loaded:",
    os.getenv("QIANFAN_API_KEY")[:20] + "..." if os.getenv(
        "QIANFAN_API_KEY",
    ) else "None",
)


class ChatOpenAIWithTokenCounting(ChatOpenAI):
    def get_num_tokens_from_messages(self, messages: list[BaseMessage]) -> int:
        try:
            encoding = tiktoken.get_encoding("cl100k_base")
            return sum(len(encoding.encode(str(m.content))) + 3 for m in messages)
        except Exception:
            return sum(len(str(m.content)) for m in messages) + 3 * len(messages)


api_key = os.getenv("QIANFAN_API_KEY")
llm = ChatOpenAIWithTokenCounting(
    model="ernie-5.5-flash-preview",
    api_key=api_key,
    base_url="https://qianfan.baidubce.com/v2",
)

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是聊天机器人，请根据上下文回答用户问题"),
    MessagesPlaceholder("history"),
    ("human", "{query}"),
])

memory_buffer = ConversationSummaryBufferMemory(
    max_token_limit=300,
    return_messages=True,
    input_key="query",
    output_key="output",
    llm=llm,  # 摘要也用同一个千帆模型
)

chain = (
    RunnablePassthrough.assign(
        history=RunnableLambda(memory_buffer.load_memory_variables) | itemgetter(
            "history",
        ),
    )
    | chat_prompt
    | llm
    | StrOutputParser()
)

while True:
    query = input("query: ")
    if query == "q":
        break

    chain_input = {"query": query}
    output = ""

    for chunk in chain.stream(chain_input):
        output += chunk
        print(chunk, flush=True, end="")

    memory_buffer.save_context(chain_input, {"output": output})
    print()
    print("history:", memory_buffer.load_memory_variables({}))
