importimport httpx

from clients.base_client import BaseClient


class HHClient(BaseClient):
    # Dictionaries
    def get_dictionaries(self, params: dict | None = None) -> httpx.Response:
        return self.get("/dictionaries", params=params)

    def get_areas(self, params: dict | None = None) -> httpx.Response:
        return self.get("/areas", params=params)

    def get_industries(self) -> httpx.Response:
        return self.get("/industries")

    def get_professional_roles(self) -> httpx.Response:
        return self.get("/professional_roles")

    def get_languages(self) -> httpx.Response:
        return self.get("/languages")

    def get_metro(self, city_id: int | str) -> httpx.Response:
        return self.get(f"/metro/{city_id}")

    # Suggests
    def get_skill_suggests(self, text: str | None = None) -> httpx.Response:
        params = {"text": text} if text is not None else None
        return self.get("/suggests/skill_set", params=params)

    def get_position_suggests(self, text: str) -> httpx.Response:
        return self.get("/suggests/positions", params={"text": text})

    def get_area_suggests(self, text: str) -> httpx.Response:
        return self.get("/suggests/areas", params={"text": text})

    def get_company_suggests(self, text: str) -> httpx.Response:
        return self.get("/suggests/companies", params={"text": text})

    # Negative / Restricted endpoints
    def get_vacancies(self, params: dict | None = None) -> httpx.Response:
        return self.get("/vacancies", params=params)

    def get_employers(self, params: dict | None = None) -> httpx.Response:
        return self.get("/employers", params=params)

    # Methods
    def post_dictionaries(self) -> httpx.Response:
        return self.post("/dictionaries")

    def delete_metro(self, city_id: int | str) -> httpx.Response:
        return self.delete(f"/metro/{city_id}")

    def head_dictionaries(self) -> httpx.Response:
        return self.head("/dictionaries")

