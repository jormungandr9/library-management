import unittest
from datetime import date, timedelta
from library import Catalog, CirculationService
from library import policy


class LoanRenewalTest(unittest.TestCase):
    def setUp(self) -> None:
        self.catalog = Catalog()
        self.catalog.add_book("978-7-111-63666-3", "软件工程导论", "张海藩", copies=2)
        self.service = CirculationService(self.catalog)

    def test_renew_extends_due_date_up_to_limit(self) -> None:
        borrow_day = date(2026, 11, 2)
        loan = self.service.borrow_book("stu_09", "978-7-111-63666-3", borrow_day)
        initial_due = loan.due_date

        renewed = self.service.renew_loan(loan.loan_id, borrow_day + timedelta(days=7))
        self.assertEqual(renewed.renew_count, 1)
        self.assertEqual(renewed.due_date, initial_due + timedelta(days=policy.RENEWAL_EXTEND_DAYS))

        renewed_twice = self.service.renew_loan(loan.loan_id, borrow_day + timedelta(days=10))
        self.assertEqual(renewed_twice.renew_count, 2)

        with self.assertRaises(ValueError):
            self.service.renew_loan(loan.loan_id, borrow_day + timedelta(days=12))

    def test_overdue_loan_cannot_be_renewed_and_active_list_filters_returned(self) -> None:
        borrow_day = date(2026, 11, 2)
        loan = self.service.borrow_book("stu_09", "978-7-111-63666-3", borrow_day)
        self.assertEqual(len(self.service.list_active_loans("stu_09")), 1)

        with self.assertRaises(ValueError):
            self.service.renew_loan(loan.loan_id, loan.due_date + timedelta(days=1))

        self.service.return_book(loan.loan_id, loan.due_date)
        self.assertEqual(len(self.service.list_active_loans("stu_09")), 0)


if __name__ == "__main__":
    unittest.main()
