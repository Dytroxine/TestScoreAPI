import aiohttp

API_URL = "http://api:8000"

class ApiClient:
    def __init__(self, base_url=API_URL):
        self.base_url = base_url

    async def register(self, telegram_id: int, first_name: str, last_name: str):
        url = f"{self.base_url}/students/"
        payload = {
            "telegram_id": telegram_id,
            "first_name": first_name,
            "last_name": last_name
        }
        async with aiohttp.ClientSession() as session:
            async with session.post(url, json=payload) as resp:
                return resp.status

    async def add_score(self, telegram_id: int, subject: str, score: int):
        async with aiohttp.ClientSession() as session:
            async with session.post(
                    f"{self.base_url}/scores/",
                    json={
                        "telegram_id": telegram_id,
                        "subject": subject,
                        "score": score,
                    }
            ) as resp:
                return resp.status

    async def get_scores(self, telegram_id: int):
        url = f"{self.base_url}/scores/{telegram_id}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as resp:
                if resp.status != 200:
                    return {}
                return await resp.json()
