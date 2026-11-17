from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class Book:
    isbn: str
    title: str
    author: str
    total_copies: int
    available_copies: int


@dataclass
class LoanRecord:
    loan_id: str
    isbn: str
    member_id: str
    borrow_date: date
    due_date: date
    return_date: Optional[date] = None
    renew_count: int = 0
    overdue_fee: float = 0.0

    @property
    def is_returned(self) -> bool:
        return self.return_date is not None
