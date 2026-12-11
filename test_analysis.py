import unittest
import pandas as pd
from analyze import clean
class CleaningTests(unittest.TestCase):
    def test_quality_and_money(self):
        row={'sale_id':'A','date':'2026-01-01','product':'Pen','category':'Stationery','region':' ','quantity':3,'unit_price':0.1}
        df,bad,audit=clean(pd.DataFrame([row,row,{**row,'sale_id':'B','quantity':-1}]))
        self.assertEqual(len(df),1);self.assertEqual(len(bad),1)
        self.assertEqual(df.iloc[0]['revenue_cents'],30)
        self.assertEqual(df.iloc[0]['region'],'Unknown')
        self.assertEqual(audit['exact_duplicates_removed'],1)
    def test_conflicting_ids_fail(self):
        row={'sale_id':'A','date':'2026-01-01','product':'Pen','category':'Stationery','region':'North','quantity':1,'unit_price':1}
        with self.assertRaises(ValueError):clean(pd.DataFrame([row,{**row,'quantity':2}]))
if __name__=='__main__':unittest.main()
