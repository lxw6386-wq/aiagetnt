import pytest

from pkg.response import HttpCode


class TestHandler:
    """app控制器测试方法"""

    @pytest.mark.parametrize("query", [None, "你好,hi"])
    def test_completion(self, query, client):
        resp = client.post("/app/completion", json={"query": query})
        if query is None:
            assert resp.json.get("code") == HttpCode.VALIDATION_ERROR
        else:
            assert resp.json.get("code") == HttpCode.SUCCESS

        print("响应内容", resp.json)
