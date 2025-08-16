import unittest
import mean_var_std

class UnitTests(unittest.TestCase):
    def test_calculate(self):
        actual = mean_var_std.calculate([0,1,2,3,4,5,6,7,8])
        expected = {
            'mean': [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0],
            'variance': [[6.0, 6.0, 6.0], [0.6666666666666666]*3, 6.666666666666667],
            'standard deviation': [[2.449489742783178]*3, [0.816496580927726]*3, 2.581988897471611],
            'max': [[6, 7, 8], [2, 5, 8], 8],
            'min': [[0, 1, 2], [0, 3, 6], 0],
            'sum': [[9, 12, 15], [3, 12, 21], 36]
        }
        self.assertEqual(actual, expected, "Expected different output when calling 'calculate()' with [0,1,2,3,4,5,6,7,8]")
    
    def test_calculate_with_too_few_numbers(self):
        with self.assertRaises(ValueError) as context:
            mean_var_std.calculate([2,6,2,8,4,0,1,])
        self.assertEqual(str(context.exception), "List must contain nine numbers.", "Expected ValueError when passing list with incorrect length")
