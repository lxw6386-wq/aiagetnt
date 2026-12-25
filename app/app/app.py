import dotenv
from injector import Injector, Binder, Module

from internal.router import Router
from internal.server import Http
from config import Config
from internal.extension.database_extension import db
from flask_sqlalchemy import SQLAlchemy
from moduel import ExtensionModule

# 将env配置加载到环境中变量
dotenv.load_dotenv()

config = Config()

injector = Injector([ExtensionModule])

app = Http(
    __name__,
    conf=config,
    db=injector.get(SQLAlchemy),
    router=injector.get(Router),
)

if __name__ == '__main__':
    app.run()
