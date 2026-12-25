import os

from flask import request
from openai import OpenAI
from internal.schema.app_schema import CompletionReq
from pkg.response import success_json, validate_error_json
from internal.exception import FailException


class AppHandler:
    '''测试接口'''

    def ping(self):
        raise FailException("数据未找到")

    def completion(self):
        '''聊天接口'''
        # 请求参数校验
        req = CompletionReq()
        if not req.validate():
            return validate_error_json(req.errors)

        query = request.json.get("query")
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
        return success_json({"content": content})
