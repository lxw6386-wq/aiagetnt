import dotenv
from langchain_community.chat_message_histories import FileChatMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.runnables import RunnableWithMessageHistory

dotenv.load_dotenv()
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

from langchain_openai import ChatOpenAI

store = {}


def get_session_history(session_id: str) -> BaseChatMessageHistory:
    if session_id not in store:
        store[session_id] = FileChatMessageHistory(
            f"/code/study/chatWithMessageHistory/{session_id}.txt",
        )
    return store[session_id]


chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是聊天机器人，请根据上下文回答用户问题"),
    MessagesPlaceholder("history"),
    ("human", "{query}"),
])

chat_openai = ChatOpenAI(model="glm-5.3-flashx", streaming=True)

chain = chat_prompt | chat_openai | StrOutputParser()

message_history = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="query",
    history_messages_key="history", )

while True:
    query = input("query")
    if query == "q":
        exit(0)

    chain_stream = message_history.stream(
        {"query": query},
        config={"configurable": {"session_id": "kai"}},
    )

    output = ""
    for chunk in chain_stream:
        output += chunk
        print(chunk, flush=True, end='')
    print()
