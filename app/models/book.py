from decimal import Decimal
from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped , mapped_column, relationship
from app.db.database import Base

if TYPE_CHECKING:
    from app.models.user import User

class Book(Base):
    __tablename__ = "books"
    __table_args__ = (
        UniqueConstraint(
            "owner_id", "title", "author", name="uq_books_owner_title_author"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(200))
    author: Mapped[str] = mapped_column(String(100), index=True)
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))

    owner_id: Mapped[int] = mapped_column(
        ForeignKey(
            "users.id",
            ondelete="CASCADE",
            name="fk_books_owner_id_users"),
            index=True,
    
    )
    owner: Mapped["User"] = relationship(back_populates="books")
