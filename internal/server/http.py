import os

from flask import Flask
from flask_cors import CORS
from flask_migrate import Migrate

from config import Config
from internal.exception import CustomException
from internal.router import Router
from pkg.custom_sqlalchemy import SQLAlchemy
from pkg.response import Response, HttpCode, json


class Http(Flask):
    """app 服务引擎"""

    def __init__(
        self,
        *args,
        conf: Config,
        db: SQLAlchemy,
        migrate: Migrate,
        router: Router,
        **kwargs,
    ):
        # 1. 调用父类构造器初始化
        super().__init__(*args, **kwargs)
        # 2. 初始化应用配置
        self.config.from_object(conf)
        # 3. 注册绑定异常处理
        self.register_error_handler(Exception, self._register_error_handler)
        # 4. 初始化flask扩展
        db.init_app(self)
        migrate.init_app(self, db, "internal/migration")
        # 5.CORS处理
        CORS(
            self,
            resources={
                r"/*": {
                    "origins": [
                        "http://localhost:5173",
                        "http://127.0.0.1:5173",
                    ],
                    "supports_credentials": True,
                    "methods": ["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
                    "allow_headers": ["Content-Type", "Authorization"],
                },
            },
        )
        # 6. 注册应用路由
        router.register_router(self)

    def _register_error_handler(self, error: Exception):
        # 判断是不是自定义异常
        if isinstance(error, CustomException):
            return json(
                Response(
                    code=error.code,
                    message=error.message,
                    data=error.data if error.data is not None else {},
                ),
            )
        if self.debug or os.getenv("flask_env") == "development":
            raise error

        # 如果不是
        return json(Response(code=HttpCode.FAILED, message=str(error), data={}))
