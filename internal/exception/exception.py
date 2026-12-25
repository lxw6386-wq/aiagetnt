from dataclasses import field

from pkg.response import HttpCode
from typing import Any


class CustomException(Exception):
    """基础自定义异常信息"""
    code: HttpCode = HttpCode.FAILED
    message: str = ""
    data: Any = field(default_factory=dict)

    def __init__(self, message: str = None, data: Any = None):
        self.message = message
        self.data = data


class FailException(CustomException):
    """通用失败异常"""
    pass


class NotFoundException(CustomException):
    """未找到数据异常"""
    code = HttpCode.NOT_FOUND


class UnauthorizedException(CustomException):
    code = HttpCode.UNAUTHORIZED


class ForbiddenException(CustomException):
    code = HttpCode.FORBIDDEN


class validateException(CustomException):
    code = HttpCode.VALIDATION_ERROR
