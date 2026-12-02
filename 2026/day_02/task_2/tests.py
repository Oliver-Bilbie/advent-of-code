import unittest
import solution


class TestSolution(unittest.TestCase):
    def test_solve_example_case_1(self):
        """Test that the example input gives the correct result."""
        want = 32
        got = solution.result("rybryb")
        self.assertEqual(want, got)

    def test_solve_example_case_2(self):
        """Test that the example input gives the correct result."""
        want = 33
        got = solution.result("vrvbvg")
        self.assertEqual(want, got)

    def test_solve_example_case_3(self):
        """Test that the example input gives the correct result."""
        want = 55
        got = solution.result("groovyyoyo")
        self.assertEqual(want, got)

    def test_solve_example_case_4(self):
        """Test that the example input gives the correct result."""
        want = 103
        got = solution.result("roygbvroygbvroygbv")
        self.assertEqual(want, got)


if __name__ == "__main__":
    unittest.main()
