import os

import dotenv
from openai import OpenAI

dotenv.load_dotenv()


class ConversationMemory:
    def __init__(self, summary: str, chatHistory: list, max_tokens: int = 300, ):
        self.summary = summary
        self.chatHistory = [] if chatHistory is None else chatHistory
        self.max_tokens = max_tokens
        self._client = OpenAI(base_url=os.getenv("OPENAI_API_BASE"))

    @classmethod
    def get_num_tokens(cls, query: str) -> int:
        return len(query)

    def save_context(self, human_query: str, ai_content: str) -> None:
        self.chatHistory.append({"human_query": human_query, "ai_content": ai_content})
        buffer_string = self.get_buffer_string()
        tokens = self.get_num_tokens(buffer_string)
        if tokens > self.max_tokens:
            first_chat = self.chatHistory[0]
            print("新摘要生成中")
            self.summary = self.summory_text(
                self.summary,
                f"Human_query: {first_chat.get('human_query')}\nAI: {first_chat.get('ai_content')}", )
            print("新摘要生成成功", self.summary)
            del self.chatHistory[0]

    def get_buffer_string(self):
        buffer: str = ""
        for chunk in self.chatHistory:
            buffer += f"{chunk.get('human_query')}\n{chunk.get('ai_content')}\n\n"
        return buffer.strip()

    def load_memory_variables(self) -> dict:
        buffer_string = self.get_buffer_string()
        return {
            "chatHistory": f"{self.summary}\n历史信息:{buffer_string}\n",
        }

    def summory_text(self, original_summary: str, new_line: str) -> str:
        prompt = f"""你是一个强大的聊天机器人，请根据用户提供的谈话内容，总结摘要，并将其添加到先前提供的摘要中，返回一个新的摘要，除了新摘要其他任何数据都不要生成，如果用户的对话信息里有一些关键的信息，比方说姓名、爱好、性别、重要事件等等，这些全都要包括在生成的摘要中，摘要尽可能要还原用户的对话记录。

请不要将<example>标签里的数据当成实际的数据，这里的数据只是一个示例数据，告诉你该如何生成新摘要。

<example>
当前摘要：人类会问人工智能对人工智能的看法，人工智能认为人工智能是一股向善的力量。

新的对话：
Human：为什么你认为人工智能是一股向善的力量？
AI：因为人工智能会帮助人类充分发挥潜力。

新摘要：人类会问人工智能对人工智能的看法，人工智能认为人工智能是一股向善的力量，因为它将帮助人类充分发挥潜力。
</example>

====================以下的数据是实际需要处理的数据====================

当前摘要：{original_summary}

新的对话：
{new_line}
请帮用户将上面的信息生成新摘要。"""
        completion = self._client.chat.completions.create(
            model="glm-5.3-flashx",
            messages=[{"role": "user", "content": prompt, }, ], )
        return completion.choices[0].message.content


# 创建客户端
open_ai = OpenAI(base_url=os.getenv("OPENAI_API_BASE"))
conversation_memory = ConversationMemory("", [], 300)

# 创建人机对话循环
while True:
    query = input('Human')
    if query == 'q':
        break

    memory_variables = conversation_memory.load_memory_variables()
    answer_prompt = (
        "请根据对应上下文与用户提问解决问题，\n\n"
        f"{memory_variables.get('chatHistory')}\n\n"
        f"用户的提问是:{query}\n\n"
    )

    # 向ai发起请求
    response = open_ai.chat.completions.create(
        model="glm-5.3-flashx",
        messages=[{"role": "user", "content": answer_prompt, }, ],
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
    print()
    conversation_memory.save_context(query, ai_content)
