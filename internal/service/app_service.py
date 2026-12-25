import uuid
from dataclasses import dataclass

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from injector import inject

from internal.model import App


@inject
@dataclass
class AppService:
    db: SQLAlchemy

    def create_app(self):
        # 创建模型实体类
        app = App(
            name="测试机器人",
            account_id=uuid.uuid4(),
            icon="",
            description="这是一个简单的聊天机器人",
        )
        self.db.session.add(app)
        self.db.session.commit()
        return app

    def get_app(self, id: uuid.UUID) -> App:
        return self.db.session.query(App).get(id)

    def update_app(self, id: uuid.UUID) -> App:
        app = self.get_app(id)
        app.name = "嘻嘻"
        self.db.session.commit()
        return app

    def delete_app(self, id: uuid.UUID) -> App:
        app = self.get_app(id)
        self.db.session.delete(app)
        self.db.session.commit()
        return app
