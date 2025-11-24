import httpx


class BaseClient:
    def __init__(self, base_url: str, timeout: int = 60, retries: int = 3):
        self.base_url = base_url
        self.retries = retries
        self.transport = httpx.AsyncHTTPTransport(retries=self.retries)
        self.client = httpx.AsyncClient(
            base_url=base_url, timeout=timeout, transport=self.transport
        )
