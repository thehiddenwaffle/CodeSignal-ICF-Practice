import unittest

from ..solution_impl import Solution


class TestLevel1(unittest.TestCase):
    def setUp(self):
        self.exchange = Solution()

    def test_level_1_basic_1(self):
        self.assertTrue(self.exchange.create_account(1, "alice"))
        self.assertFalse(self.exchange.create_account(2, "alice"))
        self.assertTrue(self.exchange.create_account(3, "Alice"))
        self.assertTrue(self.exchange.create_account(4, "bob"))

    def test_level_1_edge_cases_1(self):
        self.assertFalse(self.exchange.buy(1, "ghost", 1, 10, 5))

    def test_level_1_edge_cases_2(self):
        self.assertFalse(self.exchange.sell(1, "ghost", 1, 10, 5))

    def test_level_1_basic_2(self):
        self.exchange.create_account(1, "alice")
        self.assertTrue(self.exchange.buy(2, "alice", 1, 10, 5))
        self.assertFalse(self.exchange.sell(3, "alice", 1, 11, 1))
        self.assertTrue(self.exchange.sell(4, "alice", 1, 10, 1))

    def test_level_1_basic_3(self):
        self.exchange.create_account(1, "alice")
        self.exchange.buy(2, "alice", 1, 10, 5)
        self.exchange.buy(3, "alice", 1, 10, 7)
        self.assertFalse(self.exchange.sell(4, "alice", 1, 21, 1))
        self.assertTrue(self.exchange.sell(5, "alice", 1, 20, 1))

    def test_level_1_basic_4(self):
        self.exchange.create_account(1, "alice")
        self.exchange.buy(2, "alice", 1, 10, 5)
        self.assertTrue(self.exchange.sell(3, "alice", 1, 4, 8))
        self.assertFalse(self.exchange.sell(4, "alice", 1, 7, 1))
        self.assertTrue(self.exchange.sell(5, "alice", 1, 6, 1))

    def test_level_1_edge_cases_3(self):
        self.exchange.create_account(1, "alice")
        self.exchange.buy(2, "alice", 1, 5, 5)
        self.assertFalse(self.exchange.sell(3, "alice", 1, 6, 5))
        self.assertTrue(self.exchange.sell(4, "alice", 1, 5, 5))

    def test_level_1_edge_cases_4(self):
        self.exchange.create_account(1, "alice")
        self.exchange.buy(2, "alice", 1, 5, 5)
        self.exchange.sell(3, "alice", 1, 5, 5)
        self.assertFalse(self.exchange.sell(4, "alice", 1, 1, 5))

    def test_level_1_edge_cases_5(self):
        self.exchange.create_account(1, "alice")
        self.exchange.create_account(1, "bob")
        self.exchange.buy(2, "alice", 1, 5, 5)
        self.assertFalse(self.exchange.sell(3, "alice", 2, 1, 5))
        self.assertFalse(self.exchange.sell(4, "bob", 1, 1, 5))
        self.assertTrue(self.exchange.sell(5, "alice", 1, 5, 5))

    def test_level_1_edge_cases_6(self):
        self.exchange.create_account(1, "alice")
        self.exchange.create_account(1, "bob")
        self.exchange.buy(2, "alice", 1, 10, 5)
        self.exchange.sell(3, "alice", 1, 10, 5)
        self.exchange.buy(4, "alice", 1, 4, 9)
        self.assertFalse(self.exchange.sell(5, "alice", 1, 5, 1))
        self.assertTrue(self.exchange.sell(6, "alice", 1, 4, 1))
        self.exchange.buy(7, "bob", 1, 100, 1)
        self.assertFalse(self.exchange.sell(8, "bob", 1, 101, 1))
        self.assertTrue(self.exchange.sell(9, "bob", 1, 100, 1))
        self.exchange.buy(10, "bob", 2, 5, 0)
        self.assertTrue(self.exchange.sell(11, "bob", 2, 5, 0))


if __name__ == "__main__":
    unittest.main()
