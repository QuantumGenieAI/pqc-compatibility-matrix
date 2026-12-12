import unittest
from query import read, select


class Directory(unittest.TestCase):
    def test_contract(self):
        rows = read()
        self.assertGreater(len(rows), 0)
        self.assertEqual(len(rows), len({r["id"] for r in rows}))
        for row in rows:
            self.assertEqual(set(row), set(["id","product","version","scope","mechanism","evidence","source"]))
            self.assertTrue(all(isinstance(x, str) and x.strip() for x in row.values()))
            self.assertTrue(row["source"].startswith("https://"))
            self.assertIn(row["evidence"], ("documented", "reproduced"))

    def test_filters(self):
        rows = select(read(), ["product=openssl", "evidence=reproduced"])
        self.assertEqual([row["id"] for row in rows], ["cap-8"])
        self.assertEqual(select(read(), ["id=missing"]), [])
        with self.assertRaises(ValueError):
            select(read(), ["typo=x"])
