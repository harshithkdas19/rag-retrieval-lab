import unittest
import pandas as pd
from app import evaluate
from streamlit.testing.v1 import AppTest

class Tests(unittest.TestCase):

    def test_rank(self):
        example = pd.DataFrame({"question":["hat", "zzz"], "document":["hat","cat"]})
        self.assertEqual(evaluate(example, 0).reciprocal_rank.tolist(), [1, 0])

    def test_ui(self):
        page = AppTest.from_file("app.py").run(timeout=60)
        self.assertFalse(page.exception)
        self.assertEqual(len(page.metric), 3)
