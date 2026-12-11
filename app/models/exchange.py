from sqlalchemy import DateTime, ForeignKey, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base
from app.models.user import User
from app.models.loot import Loot

class Exchange(Base):
    __tablename__ = "exchange"
    id: Mapped[int] = mapped_column(primary_key=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    borrower_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    loot_id: Mapped[int] = mapped_column(ForeignKey("loot.id"), nullable=False)

    owner: Mapped["User"] = relationship("User", back_populates="exchanges_give", foreign_keys=[owner_id])
    borrower: Mapped["User"] = relationship("User", back_populates="exchanges_get", foreign_keys=[borrower_id])
    loot: Mapped["Loot"] = relationship(foreign_keys=[loot_id], back_populates="exchanges")

