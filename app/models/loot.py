from sqlalchemy import DateTime, ForeignKey, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base
from app.models.user import User
from app.models.exchange import Exchange

import enum

class LootQuality(str, enum.Enum):
    NEW = "New"
    GOOD = "Good"
    WARN = "Worn"
    DAMAGED = "Damaged"

class LootCategory(str, enum.Enum):
    VIDEO_GAME = "Game"
    BOOK = "Book"
    COMICS = "Comics"
    BOARD_GAME = "Board Game"


class Loot(Base):
    __tablename__ = "loot"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    quality: Mapped[LootQuality] = mapped_column(enum.Enum(LootQuality), nullable=False)
    category: Mapped[LootCategory] = mapped_column(enum.Enum(LootCategory), nullable=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)
    borrower_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=True)

    owner: Mapped["User"] = relationship(foreign_keys=[owner_id], back_populates="loot_owned")
    borrower: Mapped["User | None"] = relationship(foreign_keys=[borrower_id], back_populates="loot_borrowed")
    exchanges: Mapped[list["Exchange"]] = relationship(foreign_keys=[Exchange.loot_id], back_populates="loot")