import os

import dotenv

dotenv.load_dotenv()

from openai import OpenAI
from langchain_community.chat_message_histories import FileChatMessageHistory

# 创建客户端
open_ai = OpenAI(base_url=os.getenv("OPENAI_API_BASE"))
file_chat_history = FileChatMessageHistory("./memory.txt")

# 创建人机对话循环
while True:
    query = input('Human')
    if query == 'q':
        break

    messages = [
        {"role": "system", "content": "你是聊天机器人，可根据上下文回复聊天信息。"},
    ]
    for msg in file_chat_history.messages:
        if msg.type == "human":
            messages.append({"role": "user", "content": msg.content})
        else:
            messages.append({"role": "assistant", "content": msg.content})
    messages.append({"role": "user", "content": query})

    # 向ai发起请求
    response = open_ai.chat.completions.create(
        model="glm-5.3-flashx",
        messages=messages,  # ✅ 整段对话原样传入
        stream=True,
    )

    print("AI", flush=True, end='')
    # print(response)

    ai_content = ""

    for chunk in response:
        content = chunk.choices[0].delta.content
        if content is None:
            continue
        ai_content += content
        print(content, flush=True, end='')
    file_chat_history.add_user_message(query)
    file_chat_history.add_ai_message(ai_content)
    print()
