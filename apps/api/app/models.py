from datetime import date, datetime
from typing import List, Optional

from sqlalchemy import Column, JSON
from sqlmodel import Field, Relationship, SQLModel


class Transaction(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    amount: float
    currency: str = Field(default="USD")
    transaction_date: date
    merchant: str = Field(index=True)
    description: str

    classification: Optional["Classification"] = Relationship(
        back_populates="transaction"
    )
    meta_info: Optional["TransactionMeta"] = Relationship(
        back_populates="transaction"
    )


class Classification(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    transaction_id: int = Field(foreign_key="transaction.id")
    category: str
    subcategory: str
    necessity_level: str
    is_recurring: bool = Field(default=False)
    is_impulse_buy: bool = Field(default=False)
    transaction: Optional[Transaction] = Relationship(back_populates="classification")


class TransactionMeta(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    transaction_id: int = Field(foreign_key="transaction.id")
    tags: List[str] = Field(sa_column=Column(JSON))
    ai_insight: Optional[str]
    transaction: Optional[Transaction] = Relationship(back_populates="meta_info")
