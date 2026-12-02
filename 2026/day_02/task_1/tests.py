import unittest
import solution


class TestSolution(unittest.TestCase):
    def test_solve_example_case_1(self):
        """Test that the example input gives the correct result."""
        want = 16
        got = solution.result("obbvb")
        self.assertEqual(want, got)

    def test_solve_example_case_2(self):
        """Test that the example input gives the correct result."""
        want = 11
        got = solution.result("roygbv")
        self.assertEqual(want, got)

    def test_solve_example_case_3(self):
        """Test that the example input gives the correct result."""
        want = 30
        got = solution.result("vbgyor")
        self.assertEqual(want, got)

    def test_solve_example_case_4(self):
        """Test that the example input gives the correct result."""
        want = 35
        got = solution.result("vvvvvv")
        self.assertEqual(want, got)


if __name__ == "__main__":
    unittest.main()
