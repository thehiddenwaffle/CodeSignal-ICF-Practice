import unittest

from ..solution import Solution


class TestLevel3(unittest.TestCase):
    def setUp(self):
        self.store = Solution()

    def test_level_3_basic_1(self):
        self.store.upload_file(1, "a.txt", 100, ttl=10)
        self.assertEqual(self.store.get_file(10, "a.txt"), 100)
        self.assertIsNone(self.store.get_file(11, "a.txt"))

    def test_level_3_basic_2(self):
        self.store.upload_file(1, "a.txt", 100)
        self.assertEqual(self.store.get_file(10**9, "a.txt"), 100)

    def test_level_3_edge_cases_1(self):
        self.store.upload_file(1, "a.txt", 100, ttl=5)
        self.assertFalse(self.store.copy_file(6, "a.txt", "b.txt"))
        self.assertIsNone(self.store.get_file(7, "b.txt"))

    def test_level_3_edge_cases_2(self):
        self.store.upload_file(1, "a1", 100, ttl=5)
        self.store.upload_file(2, "a2", 200)
        self.assertEqual(self.store.search_files(6, "a"), ["a2"])

    def test_level_3_edge_cases_3(self):
        self.store.upload_file(1, "big.txt", 23999, ttl=5)
        self.assertFalse(self.store.upload_file(2, "other.txt", 2))
        self.assertTrue(self.store.upload_file(6, "other.txt", 2))


if __name__ == "__main__":
    unittest.main()
