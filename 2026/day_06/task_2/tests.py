import unittest
import solution


class TestSolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """Read the test input file."""
        with open("../test_input.txt", "r", encoding="utf-8") as f:
            cls.test_input = f.read()

    def test_solve_example_case(self):
        """Test that the example input gives the correct result."""
        target = 7
        positions = [(11, 20), (10, 22), (12, 20)]
        want = "12,22"
        got = solution.result(self.test_input, target, positions)
        self.assertEqual(want, got)


if __name__ == "__main__":
    unittest.main()
