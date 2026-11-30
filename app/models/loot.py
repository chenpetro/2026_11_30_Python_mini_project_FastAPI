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

class LotCategory(str, enum.Enum):
    VIDEO_GAME = "Game"
    BOOK = "Book"
    COMICS = "Comics"
    BOARD_GAME = "Board Game"


class Loot(Base):
    __tablename__ = "loot"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    quality: Mapped[LootQuality] = mapped_column(enum.Enum(LootQuality), nullable=False)
    category: Mapped[LotCategory] = mapped_column(enum.Enum(LotCategory), nullable=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    borrower_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=True)
    owner: Mapped["User"] = relationship("User", back_populates="loot_owned", foreign_keys=[owner_id])
    borrower: Mapped["User"] = relationship("User", back_populates="loot_borrowed", foreign_keys=[borrower_id])
    exchanges: Mapped[list["Exchange"]] = relationship("Exchange", back_populates="loot")