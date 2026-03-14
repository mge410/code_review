from typing import Any, Dict
from httpx import AsyncClient
from models import User


class InvalidUserException(Exception):
    pass


class GetUserGateway:
    def __init__(self, client: AsyncClient) -> None:
        self._client = client

    async def get_user(self, url: str) -> User:
        response = await self._client.get(url, timeout=3)
        response.raise_for_status()
        body = response.json()

        if not self._is_valid_user(body):
            raise InvalidUserException

        return User(
            id=int(body["id"]),
            name=body["name"].strip(),
            email=body.get("email"),
            meta=body.get("meta", {}),
        )

    @staticmethod
    def _is_valid_user(payload: Dict[str, Any]) -> bool:
        return "id" in payload and "name" in payload and "@" in payload.get("email", "")
