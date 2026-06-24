import unittest

from ..solution import Solution


class TestLevel4(unittest.TestCase):
    def setUp(self):
        self.store = Solution()

    def test_level_4_basic_1(self):
        self.store.upload_file(1, "a.txt", 100)
        self.store.rollback(0)
        self.assertIsNone(self.store.get_file(1, "a.txt"))
        self.assertTrue(self.store.upload_file(2, "b.txt", 24000))

    def test_level_4_basic_2(self):
        self.store.upload_file(1, "a.txt", 100)
        self.store.upload_file(5, "b.txt", 200)
        self.store.rollback(3)
        self.assertEqual(self.store.get_file(10, "a.txt"), 100)
        self.assertIsNone(self.store.get_file(10, "b.txt"))

    def test_level_4_edge_cases_1(self):
        self.store.upload_file(1, "a.txt", 100)
        self.store.upload_file(1, "b.txt", 500)
        self.store.copy_file(5, "b.txt", "a.txt")
        self.assertEqual(self.store.get_file(6, "a.txt"), 500)
        self.store.rollback(4)
        self.assertEqual(self.store.get_file(10, "a.txt"), 100)

    def test_level_4_edge_cases_2(self):
        self.store.upload_file(1, "a.txt", 100)
        self.store.upload_file(5, "b.txt", 200)
        self.store.rollback(2)
        self.assertIsNone(self.store.get_file(10, "b.txt"))
        self.store.rollback(5)
        self.assertEqual(self.store.get_file(10, "b.txt"), 200)

    def test_level_4_edge_cases_3(self):
        self.store.upload_file(1, "a.txt", 100, ttl=5)
        self.store.upload_file(10, "b.txt", 200)
        self.store.rollback(2)
        self.assertEqual(self.store.get_file(3, "a.txt"), 100)
        self.assertIsNone(self.store.get_file(6, "a.txt"))


if __name__ == "__main__":
    unittest.main()
