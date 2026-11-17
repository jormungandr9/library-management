from datetime import date, timedelta
from typing import Dict
from .catalog import Catalog
from .models import LoanRecord
from . import policy


class CirculationService:
    """图书借阅、归还与逾期结算服务。"""

    def __init__(self, catalog: Catalog) -> None:
        self.catalog = catalog
        self._loans: Dict[str, LoanRecord] = {}
        self._seq = 0

    def active_count_for_member(self, member_id: str) -> int:
        return sum(
            1
            for loan in self._loans.values()
            if loan.member_id == member_id and not loan.is_returned
        )

    def borrow_book(self, member_id: str, isbn: str, borrow_date: date) -> LoanRecord:
        if not member_id.strip():
            raise ValueError("读者编号不能为空")
        if self.active_count_for_member(member_id) >= policy.MAX_ACTIVE_LOANS:
            raise ValueError("已达到单人最大在借册数上限")

        book = self.catalog.get_book(isbn)
        if book.available_copies <= 0:
            raise ValueError(f"图书库存不足: {book.title}")

        book.available_copies -= 1
        self._seq += 1
        loan_id = f"L{self._seq:04d}"
        record = LoanRecord(
            loan_id=loan_id,
            isbn=book.isbn,
            member_id=member_id.strip(),
            borrow_date=borrow_date,
            due_date=borrow_date + timedelta(days=policy.DEFAULT_LOAN_DAYS),
        )
        self._loans[loan_id] = record
        return record

    def calculate_overdue_fee(self, due_date: date, check_date: date) -> float:
        overdue_days = (check_date - due_date).days
        if overdue_days <= 0:
            return 0.0
        fee = round(overdue_days * policy.DAILY_OVERDUE_FEE, 2)
        return min(fee, policy.MAX_OVERDUE_FEE)

    def return_book(self, loan_id: str, return_date: date) -> LoanRecord:
        record = self.get_loan(loan_id)
        if record.is_returned:
            raise ValueError(f"借阅记录 {loan_id} 已归还")
        if return_date < record.borrow_date:
            raise ValueError("归还日期不能早于借出日期")

        record.return_date = return_date
        record.overdue_fee = self.calculate_overdue_fee(record.due_date, return_date)
        book = self.catalog.get_book(record.isbn)
        book.available_copies += 1
        return record

    def get_loan(self, loan_id: str) -> LoanRecord:
        if loan_id not in self._loans:
            raise KeyError(f"借阅记录不存在: {loan_id}")
        return self._loans[loan_id]
