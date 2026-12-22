import httpx

from clients.base_client import BaseClient


class HHClient(BaseClient):
    def get_dictionaries(self, params: dict | None = None) -> httpx.Response:
        return self.get("/dictionaries", params=params)

    def get_areas(self, params: dict | None = None) -> httpx.Response:
        return self.get("/areas", params=params)

    def get_skill_suggests(self, text: str, params: dict | None = None) -> httpx.Response:
        query = {"text": text}
        if params:
            query.update(params)
        return self.get("/suggests/skill_set", params=query)

    def head_dictionaries(self) -> httpx.Response:
        return self.head("/dictionaries")

    def post_dictionaries(self) -> httpx.Response:
        return self.post("/dictionaries")

    def delete_dictionaries(self) -> httpx.Response:
        return self.delete("/dictionaries")
