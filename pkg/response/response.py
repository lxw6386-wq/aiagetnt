from dataclasses import field, dataclass
from typing import Any

from flask import jsonify

from .http_code import HttpCode


@dataclass
class Response:
    """基础http 响应模型"""
    code: HttpCode = HttpCode.SUCCESS
    message: str = ""
    data: Any = field(default_factory=dict)


def json(data: Response = None):
    """基础响应接口"""
    return jsonify(data=data), 200


def success_json(data: Any = None):
    """成功响应接口"""
    return jsonify(code=HttpCode.SUCCESS, message="", data=data), 200


def success(data: Any = None):
    return jsonify(Response(code=HttpCode.SUCCESS, message="", data=data))


def fail_json(data: Any = None):
    return jsonify(Response(code=HttpCode.FAILED, message="", data=data))


def validate_error_json(error: dict = None):
    """数据验证错误响应"""
    first_key = next(iter(error))
    if first_key is not None:
        msg = error.get(first_key)[0]
    else:
        msg = ""
    return jsonify(Response(code=HttpCode.VALIDATION_ERROR, message=msg, data=error))


def message(code: HttpCode = None, message: str = ""):
    """基础消息响应，数据固定返回为空字典"""
    return jsonify(Response(code=code, message=message, data={}))


def success_message(msg: str = ""):
    return jsonify(Response(code=HttpCode.SUCCESS, message=msg))


def fail_message(msg: str = ""):
    return jsonify(Response(code=HttpCode.FAILED, message=msg))


def not_found_message(msg: str = ""):
    """未找到消息响应"""
    return jsonify(Response(code=HttpCode.NOT_FOUND, message=msg))


def unauthorized_message(msg: str = ""):
    return jsonify(Response(code=HttpCode.UNAUTHORIZED, message=msg))
