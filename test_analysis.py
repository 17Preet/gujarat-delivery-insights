import unittest
import pandas as pd
from analyse import clean, aggregate

class TestMetrics(unittest.TestCase):
    def test_totals(self):
        df = clean(pd.read_csv('orders.csv'))
        self.assertEqual(len(df),12000)
        totals = aggregate(df)
        self.assertEqual(totals.orders.sum(),12000)
        subset = totals.query("city=='Ahmedabad' and slot=='Evening'")
        self.assertEqual((subset.late.sum(),subset.delivered.sum()),(492,914))

    def test_boundary(self):
        df = pd.read_csv('orders.csv').head(3).copy()
        df['status'] = ['Delivered','Delivered','Cancelled']
        df['minutes'] = [30,31,None]
        df['amount'] = [20,30,90]
        totals = aggregate(clean(df))
        self.assertEqual(totals.late.sum(),1)
        self.assertEqual(totals.sales.sum(),50)
