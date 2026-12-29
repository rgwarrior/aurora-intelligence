import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engine"))
from research_utils import simple_returns, max_drawdown, monte_carlo_terminal_values, simulation_summary

class ResearchUtilsTests(unittest.TestCase):
    def test_returns(self):
        self.assertAlmostEqual(simple_returns([100, 110, 99])[0], .10)
    def test_drawdown(self):
        self.assertAlmostEqual(max_drawdown([100, 120, 90, 110]), -.25)
    def test_simulation_reproducible(self):
        a = monte_carlo_terminal_values(100, [.01, -.01], 20, 5, 11)
        b = monte_carlo_terminal_values(100, [.01, -.01], 20, 5, 11)
        self.assertEqual(a, b)
    def test_summary(self):
        s = simulation_summary([1, 2, 3, 4, 5])
        self.assertEqual(s["median"], 3)

if __name__ == "__main__":
    unittest.main()
