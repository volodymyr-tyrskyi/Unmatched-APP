from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from ....core.database import get_db
from ....repositories.cards import CardRepository

router = APIRouter(
    prefix="/",
    tags=["cards"],
)


async def get_card_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> CardRepository:
    return CardRepository(session)


@router.get("/", response_model=)
