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

    sytem_prompt = ("你是聊天机器人，可根据对应上下文回复用户信息"
                    f"<context>{file_chat_history}</context>")
    response = open_ai.chat.completions.create(
        model="glm-5.3-flashx",
        messages=[
            {"role": "user", "content": query, },
            {"role": "system", "content": sytem_prompt},
        ],
        stream=True, )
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
