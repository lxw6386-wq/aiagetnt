from dataclasses import dataclass

from flask import Flask, Blueprint
from injector import inject

from internal.handler import AppHandler


@inject
@dataclass
class Router:

    app_handler: AppHandler

    def register_router(self, app: Flask):
        '''注册路由 '''
        # 创建蓝图
        bp = Blueprint('llompos', __name__, url_prefix="")
        # 蓝图绑定控制器
        bp.add_url_rule("/ping", view_func=self.app_handler.ping)
        bp.add_url_rule(
            "/app/completion/<uuid:app_id>",
            methods=["POST"],
            view_func=self.app_handler.completion,
        )
        bp.add_url_rule(
            "/app",
            methods=["POST"],
            view_func=self.app_handler.createApp,
        )
        bp.add_url_rule("/app/<uuid:id>", view_func=self.app_handler.getApp)
        bp.add_url_rule(
            "/app/<uuid:id>",
            methods=["POST"],
            view_func=self.app_handler.updateApp,
        )
        bp.add_url_rule("/app/<uuid:id>/delete", view_func=self.app_handler.deleteApp)
        # 在路由上绑定蓝图
        app.register_blueprint(bp)
