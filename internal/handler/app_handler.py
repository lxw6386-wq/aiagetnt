import os
import uuid
from dataclasses import dataclass

from flask import request
from injector import inject
from langchain_openai import ChatOpenAI
from openai import OpenAI
from internal.schema.app_schema import CompletionReq
from internal.service import AppService
from pkg.response import success_json, validate_error_json
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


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

    def completion(self):
        '''聊天接口'''
        # 请求参数校验
        req = CompletionReq()
        if not req.validate():
            return validate_error_json(req.errors)

        prompt = ChatPromptTemplate.from_template("{query}")
        llm = ChatOpenAI(model="glm-5.3-flashx")
        ai_message = llm.invoke(prompt.invoke({"query": req.data["query"]}))
        parser = StrOutputParser()
        content = parser.invoke(ai_message)

        # query = request.json.get("query")
        # client = OpenAI(base_url=os.getenv("OPENAI_API_BASE"))
        #
        # completion = client.chat.completions.create(
        #     model="glm-5.3-flashx",
        #     messages=[
        #         {
        #             "role": "system",
        #             "content": "你是OpenAI开发的聊天机器人，请根据用户的输入回复对应信息",
        #         },
        #         {"role": "user", "content": query},
        #     ], )
        # content = completion.choices[0].message.content
        return success_json({"content": content})


from internal.exception import FailException
