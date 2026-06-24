import unittest

from ..solution_impl import Solution


class TestLevel4(unittest.TestCase):
    def setUp(self):
        self.exchange = Solution()
        self.exchange.create_account(1, "alice")
        self.exchange.create_account(1, "bob")
        self.exchange.buy(2, "alice", 1, 10, 5)
        self.exchange.buy(2, "alice", 2, 4, 3)
        self.exchange.buy(2, "alice", 3, 1, 1)

    def test_level_4_basic_1(self):
        self.assertIsNone(self.exchange.add_mutual_fund(3, "ghost", "growth", [1, 2]))
        owned = self.exchange.add_mutual_fund(3, "alice", "growth", [1, 2])
        self.assertEqual(owned, [1, 2])

    def test_level_4_basic_2(self):
        self.exchange.add_mutual_fund(3, "alice", "growth", [1, 2])
        self.assertEqual(self.exchange.check_mutual_fund(4, "alice", "growth"), 62)
        self.assertIsNone(self.exchange.check_mutual_fund(4, "bob", "growth"))
        self.assertIsNone(self.exchange.check_mutual_fund(4, "ghost", "growth"))
        self.assertIsNone(self.exchange.check_mutual_fund(4, "alice", "nonexistent"))

    def test_level_4_edge_cases_1(self):
        self.exchange.sell(3, "alice", 3, 1, 1)
        owned = self.exchange.add_mutual_fund(4, "alice", "growth", [1, 2, 3])
        self.assertEqual(owned, [1, 2])
        self.exchange.buy(5, "bob", 99, 10, 5)
        owned_by_bob = self.exchange.add_mutual_fund(6, "bob", "growth", [99])
        self.assertEqual(owned_by_bob, [])
        self.assertEqual(self.exchange.check_mutual_fund(7, "bob", "growth"), 0)
        self.exchange.add_mutual_fund(8, "alice", "growth", [1, 2, 3])
        self.assertEqual(self.exchange.check_mutual_fund(9, "alice", "growth"), 50 + 12)

    def test_level_4_edge_cases_2(self):
        self.exchange.add_mutual_fund(3, "bob", "growth", [1])
        self.assertEqual(self.exchange.check_mutual_fund(4, "bob", "growth"), 0)
        self.exchange.create_account(5, "carol")
        self.exchange.add_mutual_fund(6, "carol", "growth", [1])
        self.exchange.buy(7, "carol", 1, 2, 4)
        self.assertEqual(self.exchange.check_mutual_fund(8, "carol", "growth"), 8)
        transfer_id = self.exchange.start_transfer(9, "alice", "carol", 1, 4, 9)
        self.exchange.accept_transfer(10, transfer_id)
        self.assertEqual(self.exchange.check_mutual_fund(11, "carol", "growth"), 8 + 36)
        self.exchange.sell(12, "carol", 1, 3, 8)
        self.assertEqual(self.exchange.check_mutual_fund(13, "carol", "growth"), 22)

    def test_level_4_edge_cases_3(self):
        self.exchange.add_mutual_fund(3, "alice", "growth", [1])
        self.exchange.add_mutual_fund(4, "alice", "income", [2])
        self.assertEqual(self.exchange.check_mutual_fund(5, "alice", "growth"), 50)
        self.assertEqual(self.exchange.check_mutual_fund(5, "alice", "income"), 12)


if __name__ == "__main__":
    unittest.main()
