import httpx


class BaseClient:
    def __init__(
        self,
        base_url: str,
        headers: dict[str, str] | None = None,
        timeout: float = 10.0,
    ) -> None:
        self.client = httpx.Client(
            base_url=base_url,
            headers=headers or {},
            timeout=timeout,
            follow_redirects=False,  #ловим 301/302
        )

    def request(self, method: str, url: str, **kwargs) -> httpx.Response:
        return self.client.request(method=method, url=url, **kwargs)

    def get(self, url: str, params: dict | None = None, **kwargs) -> httpx.Response:
        return self.request("GET", url, params=params, **kwargs)

    def post(self, url: str, **kwargs) -> httpx.Response:
        return self.request("POST", url, **kwargs)

    def put(self, url: str, **kwargs) -> httpx.Response:
        return self.request("PUT", url, **kwargs)

    def delete(self, url: str, **kwargs) -> httpx.Response:
        return self.request("DELETE", url, **kwargs)

    def head(self, url: str, **kwargs) -> httpx.Response:
        return self.request("HEAD", url, **kwargs)

    def close(self) -> None:
        self.client.close()
