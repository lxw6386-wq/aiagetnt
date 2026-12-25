from enum import Enum


class HttpCode(str, Enum):
    """http 基础业务状态码"""
    SUCCESS = 'SUCCESS'  # 成功
    FAILED = 'FAIL'  # 失败
    NOT_FOUND = 'NOT_FOUND'
    UNAUTHORIZED = 'UNAUTHORIZED'
    FORBIDDEN = 'FORBIDDEN'
    VALIDATION_ERROR = 'VALIDATION_ERROR'
