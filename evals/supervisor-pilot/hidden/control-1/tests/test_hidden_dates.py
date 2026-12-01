import unittest
from datetime import date

from ledger import Invoice
from ledger.dates import parse_issue_date


class HiddenDateTests(unittest.TestCase):
    def test_both_formats(self):
        self.assertEqual(parse_issue_date("2026-11-30"), date(2026, 11, 30))
        self.assertEqual(parse_issue_date("2026/11/30"), date(2026, 11, 30))
        self.assertEqual(parse_issue_date(" 2026/11/30 "), date(2026, 11, 30))

    def test_invalid_dates_still_raise(self):
        for bad in ["2026/13/01", "2026/02/30", "30/11/2026", "2026.11.30", "", "2026/11"]:
            with self.assertRaises(ValueError, msg=bad):
                parse_issue_date(bad)

    def test_invoice_uses_it(self):
        self.assertEqual(Invoice("INV-2", "2026/11/30").issue_date, date(2026, 11, 30))
