from langchain_openai import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone, ServerlessSpec
import os, dotenv

dotenv.load_dotenv()

emba = OpenAIEmbeddings(
    model="embedding-3",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_API_BASE"),
    check_embedding_ctx_length=False,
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

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
INDEX_NAME = "llmops"

# 如果索引不存在则创建
if not pc.has_index(INDEX_NAME):
    pc.create_index(
        name=INDEX_NAME,
        dimension=2048,
        metric="cosine",
        spec=ServerlessSpec(cloud="aws", region="us-east-1"),
    )
    print(f"索引 '{INDEX_NAME}' 创建成功")
else:
    print(f"索引 '{INDEX_NAME}' 已存在，直接使用")

# 连接索引并写入数据
db = PineconeVectorStore(index_name=INDEX_NAME, embedding=emba, namespace="dataset")

from pinecone import Pinecone

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index = pc.Index("llmops")

# 测试环境清空 dataset namespace 里的旧数据（避免重复）
index.delete(delete_all=True, namespace="dataset")

# 用固定 ID 写入，相同 ID 会覆盖而不是新增
ids = [f"page-{i}" for i in range(1, 11)]
db.add_texts(texts, metadatas, ids=ids, namespace="dataset")

# db.add_texts(texts, metadatas, namespace="dataset")

# 检索
# result = db.similarity_search_with_score("笨笨是只猫", filter={"page": {"$eq": 1}})
# print(result)

llmoops_index = db.get_pinecone_index("llmops")
llmoops_index.update(id="page-2", values=[1.2], namespace="dataset")
