import unittest

from ..solution_impl import Solution


class TestLevel2(unittest.TestCase):
    def setUp(self):
        self.exchange = Solution()
        self.exchange.create_account(1, "alice")
        self.exchange.create_account(1, "bob")

    def test_level_2_basic_1(self):
        self.exchange.buy(2, "alice", 1, 10, 5)
        self.exchange.buy(2, "bob", 1, 10, 10)
        self.assertEqual(self.exchange.activity_leaders(2), ["bob", "alice"])
        self.assertEqual(self.exchange.activity_leaders(1), ["bob"])
        self.assertEqual(self.exchange.activity_leaders(50), ["bob", "alice"])

    def test_level_2_edge_cases_1(self):
        self.assertEqual(Solution().activity_leaders(5), [])

    def test_level_2_edge_cases_2(self):
        self.exchange.buy(2, "alice", 1, 5, 4)
        self.exchange.buy(2, "bob", 1, 4, 5)
        self.assertEqual(self.exchange.activity_leaders(2), ["bob", "alice"])
        self.exchange.create_account(3, "carol")
        self.exchange.buy(4, "carol", 1, 4, 5)
        self.assertEqual(self.exchange.activity_leaders(3), ["bob", "carol", "alice"])
        self.exchange.create_account(5, "dave")
        self.assertEqual(
            self.exchange.activity_leaders(4), ["bob", "carol", "alice", "dave"]
        )

    def test_level_2_edge_cases_3(self):
        self.exchange.buy(2, "alice", 1, 10, 5)
        self.exchange.sell(3, "alice", 1, 5, 20)
        self.exchange.buy(4, "bob", 1, 10, 10)
        self.assertEqual(self.exchange.activity_leaders(1), ["alice"])
        transfer_id = self.exchange.start_transfer(5, "alice", "bob", 1, 5, 100)
        self.assertEqual(self.exchange.activity_leaders(1), ["alice"])
        self.exchange.accept_transfer(6, transfer_id)
        self.assertEqual(self.exchange.activity_leaders(1), ["alice"])
        self.exchange.create_account(7, "carol")
        self.exchange.buy(8, "carol", 1, 10, 59)
        self.assertEqual(self.exchange.activity_leaders(2), ["alice", "bob"])


if __name__ == "__main__":
    unittest.main()
