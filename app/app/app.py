import dotenv
from flask_migrate import Migrate
from injector import Injector, Binder, Module

from internal.router import Router
from internal.server import Http
from config import Config
from internal.extension.database_extension import db
from app.app.module import ExtensionModule
from pkg.custom_sqlalchemy import SQLAlchemy

# 将env配置加载到环境中变量
dotenv.load_dotenv()

config = Config()

injector = Injector([ExtensionModule])

app = Http(
    __name__,
    conf=config,
    db=injector.get(SQLAlchemy),
    migrate=injector.get(Migrate),
    router=injector.get(Router),
)

if __name__ == '__main__':
    app.run()
