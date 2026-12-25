import os

from flask import request
from openai import OpenAI
from internal.schema.app_schema import CompletionReq


class AppHandler:
    '''测试接口'''

    def ping(self):
        return "pong"

    def completion(self):
        '''聊天接口'''
        # 请求参数校验
        req = CompletionReq()
        if not req.validate():
            return req.errors

        query = request.json.get("query")
        # client = OpenAI(
        #     api_key="9eca71557c014659a70ad34c19a7e16a.cJNcFUEnLi929WQg",
        #     base_url="https://open.bigmodel.cn/api/paas/v4/",
        # )
        client = OpenAI(base_url=os.getenv("OPENAI_API_BASE"))

        completion = client.chat.completions.create(
            model="glm-5.3-flashx",
            messages=[
                {
                    "role": "system",
                    "content": "你是OpenAI开发的聊天机器人，请根据用户的输入回复对应信息",
                },
                {"role": "user", "content": query},
            ], )
        content = completion.choices[0].message.content
        return content
