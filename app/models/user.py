from sqlalchemy import DateTime, Enum, ForeignKey, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base
from app.models.loot import Loot
from app.models.exchange import Exchange




class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    age: Mapped[int] = mapped_column(nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    loot_owned: Mapped[list["Loot"]] = relationship("Loot", back_populates="owner", foreign_keys="[Loot.owner_id]")
    loot_borrowed: Mapped[list["Loot"]] = relationship("Loot", back_populates="borrower", foreign_keys="[Loot.borrower_id]")
    exchanges_get: Mapped[list["Exchange"]] = relationship("Exchange", back_populates="borrower", foreign_keys="[Exchange.borrower_id]")
    exchanges_give: Mapped[list["Exchange"]] = relationship("Exchange", back_populates="owner", foreign_keys="[Exchange.owner_id]")




