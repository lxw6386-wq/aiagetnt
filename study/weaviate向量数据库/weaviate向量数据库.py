import os

import dotenv
from weaviate.auth import AuthApiKey

dotenv.load_dotenv()
from langchain_openai import OpenAIEmbeddings
from langchain_weaviate import WeaviateVectorStore
from weaviate.classes.query import Filter

import weaviate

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

client = weaviate.connect_to_wcs(
    cluster_url="cqoopmb4mc5chjlvlldfppcysoy.c0.us-east-1.aws.weaviate.cloud",
    auth_credentials=AuthApiKey(
        "akZoT3JIQzl3eXFXM0NKdl93WDlGSk9wUGMvRURhWlBUL3h6ZFErSFpIRmsrblUySlpFSys1QjZhbjhvPV92MjAw",
    ),
    skip_init_checks=True,  # 核心：跳过启动时的gRPC健康检查
)

from weaviate.classes.config import Configure, Property, DataType, VectorDistances

# 先删除旧集合
try:
    client.collections.delete("weaviate")
    print("旧集合已删除")
except Exception as e:
    print(f"删除集合时出错（可能不存在）: {e}")

# 使用 hfresh 索引创建新集合
client.collections.create(
    name="weaviate",
    vectorizer_config=Configure.Vectorizer.none(),
    vector_index_config=Configure.VectorIndex.hfresh(
        distance_metric=VectorDistances.COSINE,  # 指定余弦距离
    ),
    properties=[
        Property(name="text", data_type=DataType.TEXT),
        Property(name="page", data_type=DataType.INT),
    ],
)
print("新集合创建成功（hfresh 索引）")

emba = OpenAIEmbeddings(
    model="embedding-3",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_API_BASE"),
    check_embedding_ctx_length=False,  # 必须保留
)

db = WeaviateVectorStore(
    client=client,
    index_name="weaviate",
    text_key="text",
    embedding=emba,
)

# ids = db.add_texts(texts, metadatas)
# print(ids)
#
# _filters = Filter.by_property("page").greater_or_equal(5)
# print(db.similarity_search_with_relevance_scores("笨笨", filters=_filters))

retrieval = db.as_retriever()
print(retrieval.invoke("笨笨"))
