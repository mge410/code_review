import asyncio
from typing import Any, Dict, List, Tuple

from models import User
from repo import InMemoryRepo
from client import GetUserGateway, InvalidUserException


class UserService:
    def __init__(self, repo: InMemoryRepo, gateway: GetUserGateway):
        self._repo = repo
        self._gateway = gateway

    async def sync_users(self, urls: List[str]) -> Tuple[int, List[str]]:
        tasks = [self._gateway.get_user(url) for url in urls]
        errors = []

        results = await asyncio.gather(*tasks, return_exceptions=True)

        for i, r in enumerate(results):
            if isinstance(r, InvalidUserException):
                errors.append(f"{urls[i]}: invalid payload")
                continue

            if isinstance(r, Exception):
                errors.append(f"{urls[i]}: {r}")
                continue

            user: User = r
            await self._repo.save(user.id, user)

        return len(urls) - len(errors), errors


def calc_stats(repo: InMemoryRepo) -> Dict[str, Any]:
    users = list(repo.all().values())
    with_email = len([u for u in users if u.email])
    domains = {}
    for u in users:
        if u.email:
            d = u.email.split("@")[-1]
            domains[d] = domains.get(d, 0) + 1

    return {
        "total": len(users),
        "with_email": with_email,
        "top_domain": max(domains, key=domains.get) if domains else None,
    }
