from pathlib import Path
import unittest
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
class PipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df=pd.read_csv(ROOT/"data/clean/tickets_clean.csv",parse_dates=["created_at","closed_at"])
    def test_unique_ticket_ids(self):
        self.assertTrue(self.df.ticket_id.is_unique)
    def test_required_fields(self):
        self.assertFalse(self.df.ticket_id.isna().any())
        self.assertFalse(self.df.created_at.isna().all())
    def test_valid_ranges(self):
        self.assertTrue((self.df.resolution_hours.dropna()>=0).all())
        self.assertTrue(self.df.reopened.isin([True,False]).all())
    def test_sla_flags(self):
        self.assertTrue(self.df.sla_breached.dropna().isin([0,1]).all())
    def test_closed_duration_available(self):
        valid=self.df.closed_at.notna() & self.df.created_at.notna()
        self.assertTrue(self.df.loc[valid,"resolution_hours"].notna().all())
if __name__=="__main__": unittest.main(verbosity=2)
