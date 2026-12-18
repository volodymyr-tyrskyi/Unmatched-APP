import asyncio
import json
from pathlib import Path

from sqlalchemy import select

from app.core.database import SessionLocal
from app.models.hero import Hero

BASE_DIR = Path(__file__).resolve().parent.parent
json_path = BASE_DIR / "data" / "heroes.json"


async def main():

    data = json.loads(json_path.read_text(encoding="utf-8"))
    print(type(data), len(data))

    async with SessionLocal() as session:
        for item in data:
            res = await session.execute(
                select(Hero).where(Hero.name_en == item["name_en"])
            )
            if res.scalar_one_or_none() is not None:
                print(f"Already in DB: {item['name_en']}")
                continue

            hero = Hero(
                name_en=item["name_en"],
                name_ua=item["name_ua"],
                set_id=item["set_id"],
                attack_type=item["attack_type"],
                attack_type_ua=item["attack_type_ua"],
                health=item["health"],
                movement=item["movement"],
            )
            session.add(hero)

        await session.commit()


if __name__ == "__main__":
    asyncio.run(main())
