import unittest

from ..solution import Solution


class TestLevel2(unittest.TestCase):
    def setUp(self):
        self.store = Solution()

    def test_level_2_basic_1(self):
        self.store.upload_file(1, "app1", 300)
        self.store.upload_file(2, "app2", 100)
        self.store.upload_file(3, "banana", 500)
        self.assertEqual(self.store.search_files(4, "app"), ["app1", "app2"])

    def test_level_2_edge_cases_1(self):
        self.store.upload_file(1, "b", 100)
        self.store.upload_file(2, "a", 100)
        self.assertEqual(self.store.search_files(3, ""), ["a", "b"])

    def test_level_2_edge_cases_2(self):
        for i in range(12):
            self.store.upload_file(i, f"file{i}", i + 1)
        results = self.store.search_files(20, "file")
        self.assertEqual(len(results), 10)
        self.assertEqual(results[0], "file11")
        self.assertEqual(self.store.search_files(21, "zzz"), [])


if __name__ == "__main__":
    unittest.main()
