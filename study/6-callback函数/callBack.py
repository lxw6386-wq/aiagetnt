import time
from typing import Any
from uuid import UUID

import dotenv

dotenv.load_dotenv()
from langchain_core.messages import BaseMessage
from langchain_core.outputs import GenerationChunk, ChatGenerationChunk, LLMResult

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_core.callbacks import (
    StdOutCallbackHandler,
    FileCallbackHandler,
    BaseCallbackHandler,
)


class llmopsCallbackHandler(BaseCallbackHandler):
    """自定义回调处理器"""
    start_at: float = 0

    def on_chat_model_start(
        self,
        serialized: dict[str, Any],
        messages: list[list[BaseMessage]],
        *,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        tags: list[str] | None = None,
        metadata: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> Any:
        print("聊天模型开始执行--------")
        print("message", messages)
        print("serialized", serialized)
        self.start_at = time.time()

    def on_llm_end(
        self,
        response: LLMResult,
        *,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        tags: list[str] | None = None,
        **kwargs: Any,
    ) -> Any:
        end_at: float = time.time()
        print("response", response)
        print("程序消耗", end_at - self.start_at)

    def on_llm_new_token(
        self,
        token: str | list[str | dict[str, Any]],
        *,
        chunk: GenerationChunk | ChatGenerationChunk | None = None,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        tags: list[str] | None = None,
        **kwargs: Any,
    ) -> Any:
        print("token生成了")
        print("token", repr(token))


prompt = ChatPromptTemplate.from_template("{query}")

llm = ChatOpenAI(model="glm-5.3-flashx")

parser = StrOutputParser()

chain = {"query": RunnablePassthrough()} | prompt | llm | parser

msg = chain.stream(
    {"query": "你好，你是谁"},
    config={"callbacks": [StdOutCallbackHandler(), llmopsCallbackHandler()]},
)

for chunk in msg:
    print(chunk)
