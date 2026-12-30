import uuid
from dataclasses import dataclass
from operator import itemgetter
from typing import Any

from injector import inject
from langchain_classic.base_memory import BaseMemory
from langchain_classic.memory import ConversationBufferWindowMemory
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.tracers import Run
from langchain_openai import ChatOpenAI

from internal.schema.app_schema import CompletionReq
from internal.service import AppService
from pkg.response import success_json, validate_error_json
from langchain_community.chat_message_histories import FileChatMessageHistory
from langchain_core.runnables import RunnablePassthrough, RunnableLambda, RunnableConfig
from internal.exception import FailException


@inject
@dataclass
class AppHandler:
    '''测试接口'''
    app_service: AppService

    def ping(self):
        raise FailException("数据未找到")

    def createApp(self):
        app = self.app_service.create_app()
        return success_json({"message": f"应用已成功创建,id为{app.id}"})

    def getApp(self, id: uuid.UUID):
        app = self.app_service.create_app()
        return success_json(f"应用已成功获取，名字是{app.name}")

    def updateApp(self, id: uuid.UUID):
        app = self.app_service.update_app(id)
        return success_json(f"应用已成功修改，修改的名字{app.name}")

    def deleteApp(self, id: uuid.UUID):
        app = self.app_service.delete_app(id)
        return success_json(f"应用已成功删除，id为{app.id}")

    @classmethod
    def _load_memory_variables(
        cls,
        input: dict[str, Any],
        config: RunnableConfig,
    ) -> dict[str, Any]:
        configUrable = config.get("configurable", {})
        configUrableMemory = configUrable.get("memory", None)
        if configUrableMemory is not None and isinstance(
                configUrableMemory,
                BaseMemory,
        ):
            return configUrableMemory.load_memory_variables(input)
        return {"history": []}

    def _save_context(self, run_obj: Run, config: RunnableConfig) -> None:
        configUrable = config.get("configurable", {})
        configUrableMemory = configUrable.get("memory", None)
        if configUrableMemory is not None and isinstance(
                configUrableMemory,
                BaseMemory, ):
            outputs = run_obj.outputs
            if isinstance(outputs, str):
                outputs = {"output": outputs}
            configUrableMemory.save_context(run_obj.inputs, outputs)

    def completion(self, app_id: uuid.UUID):
        '''聊天接口'''
        # 请求参数校验
        req = CompletionReq()
        if not req.validate():
            return validate_error_json(req.errors)

        memory = ConversationBufferWindowMemory(
            k=3,
            input_key="query",
            output_key="output",
            return_messages=True,
            chat_memory=FileChatMessageHistory("internal/memory/chathistory.txt"),
        )

        prompt = ChatPromptTemplate.from_messages([
            ("system", "你是一个聊天机器人，请根据用户提问回答问题"),
            MessagesPlaceholder("history"),
            ("human", "{query}"),
        ])

        llm = ChatOpenAI(model="glm-5.3-flashx")
        parser = StrOutputParser()

        chain = (
                RunnablePassthrough.assign(
                    history=RunnableLambda(self._load_memory_variables, ) | itemgetter(
                        "history",
                    ),
                ) | prompt | llm | parser
        ).with_listeners(on_end=self._save_context)

        content = chain.invoke(
            {"query": req.data["query"]},
            config={"configurable": {"memory": memory}},
        )

        return success_json({"content": content})
