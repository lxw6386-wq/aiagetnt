import dotenv
from injector import Injector

from internal.router import Router
from internal.server import Http
from config import Config

# 将env配置加载到环境中变量
dotenv.load_dotenv()
injector = Injector()
config = Config()

app = Http(__name__, conf=config, router=injector.get(Router))

if __name__ == '__main__':
    app.run()
