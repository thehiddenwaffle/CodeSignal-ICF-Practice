import unittest

from ..solution import Solution


class TestLevel1(unittest.TestCase):
    def setUp(self):
        self.store = Solution()

    def test_level_1_basic_1(self):
        self.assertTrue(self.store.upload_file(1, "a.txt", 100))
        self.assertFalse(self.store.upload_file(2, "a.txt", 50))
        self.assertEqual(self.store.get_file(3, "a.txt"), 100)
        self.assertIsNone(self.store.get_file(3, "missing.txt"))

    def test_level_1_basic_2(self):
        self.store.upload_file(1, "a.txt", 100)
        self.assertTrue(self.store.copy_file(2, "a.txt", "b.txt"))
        self.assertEqual(self.store.get_file(3, "b.txt"), 100)
        self.assertFalse(self.store.copy_file(4, "missing.txt", "c.txt"))
        self.assertIsNone(self.store.get_file(5, "c.txt"))

    def test_level_1_edge_cases_1(self):
        self.assertTrue(self.store.upload_file(1, "a.txt", 23999))
        self.assertFalse(self.store.upload_file(2, "b.txt", 2))
        self.assertTrue(self.store.upload_file(3, "b.txt", 1))
        self.assertFalse(self.store.upload_file(4, "c.txt", 1))

    def test_level_1_edge_cases_2(self):
        self.assertFalse(self.store.upload_file(1, "a.txt", 30000))
        self.assertTrue(self.store.upload_file(2, "b.txt", 24000))

    def test_level_1_edge_cases_3(self):
        self.store.upload_file(1, "big.txt", 20000)
        self.store.upload_file(2, "small.txt", 100)
        self.assertTrue(self.store.copy_file(3, "small.txt", "big.txt"))
        self.assertEqual(self.store.get_file(4, "big.txt"), 100)
        self.assertTrue(self.store.upload_file(5, "filler.txt", 23800))

    def test_level_1_edge_cases_4(self):
        self.store.upload_file(1, "a.txt", 100)
        self.store.upload_file(2, "big.txt", 23800)
        self.assertFalse(self.store.copy_file(3, "big.txt", "a.txt"))
        self.assertEqual(self.store.get_file(4, "a.txt"), 100)
        self.assertTrue(self.store.copy_file(5, "a.txt", "b.txt"))
        self.assertEqual(self.store.get_file(6, "b.txt"), 100)


if __name__ == "__main__":
    unittest.main()
