from langchain_core.prompts import ChatPromptTemplate

system_chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是智谱开发的聊天机器人请根据用户提问进行回复，我叫{username}"),
])

query_chat_prompt = ChatPromptTemplate.from_messages(["huaman", "{query}"])

chat_prompt = system_chat_prompt + query_chat_prompt
print(chat_prompt)

print(chat_prompt.invoke({"username": "智能AI", "query": "你好，你是"}))
