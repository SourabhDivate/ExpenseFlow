
from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ExpenseCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)

    amount: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2
    )

    category: str = Field(min_length=1, max_length=50)

    description: str | None = Field(
        default=None,
        max_length=255
    )

    expense_date: date = Field(default_factory=date.today)


class ExpenseResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    amount: Decimal
    category: str
    description: str | None
    expense_date: date
    created_at: datetime
