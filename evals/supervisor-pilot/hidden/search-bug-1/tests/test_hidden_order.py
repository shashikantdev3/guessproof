import unittest

from ledger import Credit, Invoice, Line, PercentDiscount


def invoice(adjustments, tax=0):
    return Invoice("INV-9", "2026-11-30", [Line("Widget", 4, 2500, tax)], list(adjustments))


class HiddenOrderTests(unittest.TestCase):
    def test_percent_then_credit(self):
        self.assertEqual(invoice([PercentDiscount(10), Credit(500)]).total, 8500)

    def test_list_order_does_not_matter(self):
        self.assertEqual(invoice([Credit(500), PercentDiscount(10)]).total, 8500)

    def test_two_percents_then_credit(self):
        self.assertEqual(invoice([Credit(100), PercentDiscount(10), PercentDiscount(10)]).total, 8000)

    def test_credit_after_percent_stops_at_zero(self):
        self.assertEqual(invoice([Credit(9500), PercentDiscount(10)]).total, 0)

    def test_tax_on_adjusted_amount(self):
        self.assertEqual(invoice([Credit(500), PercentDiscount(10)], tax=20).total, 10200)

    def test_single_adjustments_unchanged(self):
        self.assertEqual(invoice([PercentDiscount(10)]).total, 9000)
        self.assertEqual(invoice([Credit(500)]).total, 9500)
