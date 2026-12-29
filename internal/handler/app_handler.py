import uuid
from dataclasses import dataclass
from operator import itemgetter

from injector import inject
from langchain_classic.memory import ConversationBufferWindowMemory
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI

from internal.schema.app_schema import CompletionReq
from internal.service import AppService
from pkg.response import success_json, validate_error_json
from langchain_community.chat_message_histories import FileChatMessageHistory
from langchain_core.runnables import RunnablePassthrough, RunnableLambda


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
                history=RunnableLambda(memory.load_memory_variables, ) | itemgetter(
                    "history",
                ),
            ) | prompt | llm | parser
        )

        content = chain.invoke({"query": req.data["query"]})

        chain_input = {"query": req.query.data}
        memory.save_context(chain_input, {"output": content})

        return success_json({"content": content})


from internal.exception import FailException
