import asyncio
import json
from pathlib import Path

from sqlalchemy import select

from app.core.database import SessionLocal
from app.models.hero import Hero
from app.models.sets import Sets

BASE_DIR = Path(__file__).resolve().parent.parent
SETS_PATH = BASE_DIR / "data" / "sets.json"
HEROES_PATH = BASE_DIR / "data" / "heroes.json"


def load_json(path: Path) -> list[dict]:
    return json.loads(path.read_text(encoding="utf-8"))


async def seed_sets(session, data: list[dict]) -> int:
    result = await session.execute(select(Sets.id))
    existing = set(result.scalars().all())

    added = 0
    for item in data:
        if item["id"] in existing:
            continue
        session.add(
            Sets(
                id=item["id"],
                name_en=item["name_en"],
                name_ua=item["name_ua"],
            )
        )
        existing.add(item["id"])
        added += 1
    return added


async def seed_heroes(session, data: list[dict]) -> int:
    result = await session.execute(select(Hero.name_en))
    existing = set(result.scalars().all())

    added = 0
    for item in data:
        if item["name_en"] in existing:
            continue
        session.add(
            Hero(
                name_en=item["name_en"],
                name_ua=item["name_ua"],
                set_id=item["set_id"],
                attack_type=item["attack_type"],
                attack_type_ua=item["attack_type_ua"],
                health=item["health"],
                movement=item["movement"],
            )
        )
        existing.add(item["name_en"])
        added += 1
    return added


async def main() -> None:
    sets_data = load_json(SETS_PATH)
    heroes_data = load_json(HEROES_PATH)

    async with SessionLocal() as session:
        sets_added = await seed_sets(session, sets_data)
        await session.flush()
        heroes_added = await seed_heroes(session, heroes_data)
        await session.commit()

    print(f"Sets: {sets_added} added, {len(sets_data) - sets_added} already in DB.")
    print(
        f"Heroes: {heroes_added} added, {len(heroes_data) - heroes_added} already in DB."
    )


if __name__ == "__main__":
    asyncio.run(main())
