import unittest
from btvn import calculate_energy_financials

class TestEnergySystem(unittest.TestCase):
    def test_financial_calculation(self):
        devs_low = [{'id': 'T1', 'old_index': 0, 'new_index': 10000}]
        total, disc, cost = calculate_energy_financials(devs_low)
        self.assertEqual(total, 10000)
        self.assertEqual(disc, 0)
        self.assertEqual(cost, 30000000)

        devs_high = [{'id': 'T2', 'old_index': 0, 'new_index': 60000}]
        total, disc, cost = calculate_energy_financials(devs_high)
        self.assertEqual(total, 60000)
        self.assertEqual(disc, 3)
        self.assertEqual(cost, 174600000)

if __name__ == '__main__':
    unittest.main()