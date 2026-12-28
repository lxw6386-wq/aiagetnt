from idlelib import history

import dotenv

dotenv.load_dotenv()
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_classic.memory import (
    ConversationBufferWindowMemory,
    ConversationSummaryBufferMemory,
)
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from operator import itemgetter

import tiktoken
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage


class ChatOpenAIWithTokenCounting(ChatOpenAI):
    def get_num_tokens_from_messages(self, messages: list[BaseMessage]) -> int:
        try:
            # 使用 tiktoken 的 cl100k_base 编码作为通用回退方案
            encoding = tiktoken.get_encoding("cl100k_base")
            num_tokens = 0
            for message in messages:
                num_tokens += len(encoding.encode(message.content))
                # 每条消息的额外开销（近似值）
                num_tokens += 3
            return num_tokens
        except Exception:
            # 如果 tiktoken 失败，回退到父类方法
            return sum(len(str(m.content)) for m in messages) + 3 * len(messages)


llm_with_counter = ChatOpenAIWithTokenCounting(
    model="glm-5.3-flashx",
    # 其他参数（如 base_url, api_key）按需添加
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
    llm=llm_with_counter,
)

# memory_variables = memory_buffer.load_memory_variables({})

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
