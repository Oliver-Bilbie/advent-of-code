import unittest
import solution


class TestSolution(unittest.TestCase):
    def test_solve_example_case_1(self):
        """Test that the example input gives the correct result."""
        test_input = """#...#
.....
.....
.....
#...#"""
        want = 1
        got = solution.result(test_input)
        self.assertEqual(want, got)

    def test_solve_example_case_2(self):
        """Test that the example input gives the correct result."""
        test_input = """....#..
.......
#......
.......
......#
.......
..#...."""
        want = 1
        got = solution.result(test_input)
        self.assertEqual(want, got)

    def test_solve_example_case_3(self):
        """Test that the example input gives the correct result."""
        test_input = """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""
        want = 6
        got = solution.result(test_input)
        self.assertEqual(want, got)

    def test_solve_example_case_4(self):
        """Test that the example input gives the correct result."""
        test_input = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""
        want = 6
        got = solution.result(test_input)
        self.assertEqual(want, got)

    def test_solve_example_case_5(self):
        """Test that the example input gives the correct result."""
        test_input = """#.###
.##.#
##.##
.#.#.
.##.#"""
        want = 5
        got = solution.result(test_input)
        self.assertEqual(want, got)

    def test_solve_example_case_6(self):
        """Test that the example input gives the correct result."""
        test_input = """#######
#######
#######
#######
#######
#######
#######"""
        want = 196
        got = solution.result(test_input)
        self.assertEqual(want, got)


if __name__ == "__main__":
    unittest.main()
