
from datetime import date, datetime, timezone
from decimal import Decimal

from sqlalchemy import Date, DateTime, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Expense(Base):

    __tablename__ = "expenses"

    # Unique expense ID
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    # Expense title
    title: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Expense amount
    amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    # Expense category
    category: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    # Optional description
    description: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    # Date of expense
    expense_date: Mapped[date] = mapped_column(
        Date,
        default=date.today,
        nullable=False
    )

    # Record creation timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
