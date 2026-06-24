import unittest

from ..solution_impl import Solution

TRANSFER_WINDOW_SECONDS = 604800


class TestLevel3(unittest.TestCase):
    def setUp(self):
        self.exchange = Solution()
        self.exchange.create_account(1, "alice")
        self.exchange.create_account(1, "bob")
        self.exchange.buy(2, "alice", 1, 10, 5)

    def test_level_3_basic_1(self):
        transfer_id = self.exchange.start_transfer(3, "alice", "bob", 1, 4, 9)
        self.assertIsNotNone(transfer_id)
        self.assertFalse(self.exchange.sell(4, "alice", 1, 7, 1))
        self.assertTrue(self.exchange.sell(5, "alice", 1, 6, 1))

    def test_level_3_basic_2(self):
        self.exchange.start_transfer(3, "alice", "bob", 1, 4, 9)
        self.exchange.create_account(4, "ref")
        self.exchange.buy(5, "ref", 1, 1, 51)
        self.assertEqual(self.exchange.activity_leaders(1), ["ref"])

    def test_level_3_edge_cases_1(self):
        self.assertIsNone(self.exchange.start_transfer(3, "alice", "alice", 1, 4, 9))
        self.assertIsNone(self.exchange.start_transfer(3, "alice", "ghost", 1, 4, 9))
        self.assertIsNone(self.exchange.start_transfer(3, "ghost", "alice", 1, 4, 9))
        self.assertIsNone(self.exchange.start_transfer(3, "alice", "bob", 1, 11, 9))
        self.assertFalse(self.exchange.sell(4, "alice", 1, 11, 1))
        self.assertTrue(self.exchange.sell(5, "alice", 1, 10, 1))

    def test_level_3_basic_3(self):
        transfer_id = self.exchange.start_transfer(3, "alice", "bob", 1, 4, 9)
        result = self.exchange.accept_transfer(4, transfer_id)
        self.assertEqual(result, f"Transfer {transfer_id} Successful")
        self.assertFalse(self.exchange.sell(5, "bob", 1, 5, 1))
        self.assertTrue(self.exchange.sell(6, "bob", 1, 4, 1))

    def test_level_3_basic_4(self):
        transfer_id = self.exchange.start_transfer(3, "alice", "bob", 1, 4, 9)
        self.exchange.accept_transfer(4, transfer_id)
        self.exchange.create_account(5, "ref_alice")
        self.exchange.buy(6, "ref_alice", 1, 1, 87)
        self.assertEqual(self.exchange.activity_leaders(1), ["ref_alice"])
        self.exchange.create_account(7, "ref_bob")
        self.exchange.buy(8, "ref_bob", 1, 1, 37)
        self.assertEqual(
            self.exchange.activity_leaders(2), ["ref_alice", "ref_bob"]
        )

    def test_level_3_edge_cases_2(self):
        self.assertEqual(self.exchange.accept_transfer(4, "does-not-exist"), "Transfer Failed")
        transfer_id = self.exchange.start_transfer(3, "alice", "bob", 1, 4, 9)
        self.exchange.accept_transfer(4, transfer_id)
        self.assertEqual(self.exchange.accept_transfer(5, transfer_id), "Transfer Failed")
        self.assertFalse(self.exchange.sell(6, "bob", 1, 5, 1))
        self.assertTrue(self.exchange.sell(7, "bob", 1, 4, 1))

    def test_level_3_edge_cases_3(self):
        start_time = 1000
        transfer_id = self.exchange.start_transfer(start_time, "alice", "bob", 1, 4, 9)
        result = self.exchange.accept_transfer(start_time + TRANSFER_WINDOW_SECONDS, transfer_id)
        self.assertEqual(result, f"Transfer {transfer_id} Successful")

    def test_level_3_edge_cases_4(self):
        start_time = 1000
        transfer_id = self.exchange.start_transfer(start_time, "alice", "bob", 1, 4, 9)
        result = self.exchange.accept_transfer(
            start_time + TRANSFER_WINDOW_SECONDS + 1, transfer_id
        )
        self.assertEqual(result, "Transfer Failed")
        self.assertFalse(self.exchange.sell(4, "alice", 1, 11, 1))
        self.assertTrue(self.exchange.sell(5, "alice", 1, 10, 1))
        self.assertFalse(self.exchange.sell(6, "bob", 1, 1, 1))
        again = self.exchange.accept_transfer(
            start_time + TRANSFER_WINDOW_SECONDS + 2, transfer_id
        )
        self.assertEqual(again, "Transfer Failed")

    def test_level_3_edge_cases_5(self):
        first = self.exchange.start_transfer(3, "alice", "bob", 1, 4, 9)
        second = self.exchange.start_transfer(4, "alice", "bob", 1, 3, 2)
        self.assertNotEqual(first, second)
        self.assertFalse(self.exchange.sell(5, "alice", 1, 4, 1))
        self.assertTrue(self.exchange.sell(6, "alice", 1, 3, 1))
        self.exchange.accept_transfer(7, second)
        self.exchange.accept_transfer(8, first)
        self.assertFalse(self.exchange.sell(9, "bob", 1, 8, 1))
        self.assertTrue(self.exchange.sell(10, "bob", 1, 7, 1))


if __name__ == "__main__":
    unittest.main()
