import unittest
from datetime import date, timedelta
from library import Catalog, CirculationService
from library import policy


class LibraryCoreTest(unittest.TestCase):
    def setUp(self) -> None:
        self.catalog = Catalog()
        self.catalog.add_book("978-7-111-63666-3", "软件工程导论", "张海藩", copies=2)
        self.catalog.add_book("978-7-115-54608-1", "深入理解计算机系统", "Randal E. Bryant", copies=1)
        self.service = CirculationService(self.catalog)

    def test_borrow_and_return_updates_inventory(self) -> None:
        today = date(2026, 11, 1)
        loan = self.service.borrow_book("stu_01", "978-7-115-54608-1", today)
        self.assertEqual(loan.due_date, today + timedelta(days=policy.DEFAULT_LOAN_DAYS))
        self.assertEqual(self.catalog.get_book("978-7-115-54608-1").available_copies, 0)

        with self.assertRaises(ValueError):
            self.service.borrow_book("stu_02", "978-7-115-54608-1", today)

        returned = self.service.return_book(loan.loan_id, today + timedelta(days=5))
        self.assertTrue(returned.is_returned)
        self.assertEqual(returned.overdue_fee, 0.0)
        self.assertEqual(self.catalog.get_book("978-7-115-54608-1").available_copies, 1)

    def test_overdue_return_calculates_capped_fee(self) -> None:
        today = date(2026, 11, 1)
        loan = self.service.borrow_book("stu_01", "978-7-111-63666-3", today)
        late_date = loan.due_date + timedelta(days=6)
        returned = self.service.return_book(loan.loan_id, late_date)
        self.assertEqual(returned.overdue_fee, 3.0)


if __name__ == "__main__":
    unittest.main()
