from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

import os, dotenv

dotenv.load_dotenv()

emba = OpenAIEmbeddings(
    model="embedding-3",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_API_BASE"),
    check_embedding_ctx_length=False,  # 必须保留
)

texts = [
    "笨笨是一只很喜欢睡觉的猫咪",
    "我喜欢在夜晚听音乐，这让我感到放松。",
    "猫咪在窗台上打盹，看起来非常可爱。",
    "学习新技能是每个人都应该追求的目标。",
    "我最喜欢的食物是意大利面，尤其是番茄酱的那种。",
    "昨晚我做了一个奇怪的梦，梦见自己在太空飞行。",
    "我的手机突然关机了，让我有些焦虑。",
    "阅读是我每天都会做的事情，我觉得很充实。",
    "他们一起计划了一次周末的野餐，希望天气能好。",
    "我的狗喜欢追逐球，看起来非常开心。",
]

metadatas = [{"page": i} for i in range(1, 11)]

# 重新生成向量库
db = FAISS.from_texts(texts, emba, metadatas=metadatas)

# 保存覆盖旧库
db.save_local("./vector/")

# 立即测试
result = db.similarity_search_with_score("笨笨是猫", k=10)
for doc, score in result:
    print(doc.metadata, doc.page_content, score)
