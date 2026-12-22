import json
import shlex
import allure
import httpx

def _build_curl(request: httpx.Request) -> str:
    parts = ["curl", "-X", request.method, shlex.quote(str(request.url))]
    for key, value in request.headers.items():
        if key.lower() not in {"host", "content-length", "accept-encoding"}:
            parts.extend(["-H", shlex.quote(f"{key}: {value}")])
    if request.content:
        parts.extend(["-d", shlex.quote(request.content.decode("utf-8", errors="replace"))])
    return " ".join(parts)


def _attach_http_details(response: httpx.Response) -> None:
    response.read()  # нужно, чтобы безопасно прочитать тело ответа внутри хука
    request = response.request

    try:
        body = response.json()
    except ValueError:
        body = response.text[:3000]

    details = {
        "request": {
            "method": request.method,
            "url": str(request.url),
            "headers": dict(request.headers),
        },
        "response": {
            "status_code": response.status_code,
            "elapsed_ms": round(response.elapsed.total_seconds() * 1000, 2),
            "body": body,
        },
    }

    allure.attach(
        json.dumps(details, indent=2, ensure_ascii=False),
        name=f"{request.method} {request.url.path} [{response.status_code}]",
        attachment_type=allure.attachment_type.JSON,
    )
    allure.attach(
        _build_curl(request),
        name=f"cURL: {request.method} {request.url.path}",
        attachment_type=allure.attachment_type.TEXT,
    )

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
            event_hooks={"response": [_attach_http_details]},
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
