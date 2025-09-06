import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-5, -3)
        self.assertEqual(result, -8)
        self.assertEqual(self.calculator.getResult(), -8)

    def test_add_positive_and_negative(self):
        result = self.calculator.add(5, -3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(5, 3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5, -3)
        self.assertEqual(result, -2)
        self.assertEqual(self.calculator.getResult(), -2)

    def test_subtract_positive_and_negative(self):
        result = self.calculator.subtract(5, -3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(5, 3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-5, -3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_multiply_positive_and_negative(self):
        result = self.calculator.multiply(5, -3)
        self.assertEqual(result, -15)
        self.assertEqual(self.calculator.getResult(), -15)

    def test_multiply_by_zero(self):
        result = self.calculator.multiply(5, 0)
        self.assertEqual(result, 0)
        self.assertEqual(self.calculator.getResult(), 0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(15, 3)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-15, -3)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_positive_and_negative(self):
        result = self.calculator.divide(15, -3)
        self.assertEqual(result, -5)
        self.assertEqual(self.calculator.getResult(), -5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)

    def test_clear(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0)

    def test_getResult(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.ui = CalculatorUI()

    @patch('builtins.input', side_effect=['1', '5', '3', '1', '10', '2', '4', '20', '5', '6'])
    @patch('builtins.print')
    def test_start_addition(self, mock_print, mock_input):
        self.ui.start()
        calls = [call.start() for call in mock_print.mock_calls]
        self.assertTrue(any("10.0 + 2.0 = 12.0" in str(call) for call in mock_print.mock_calls))
        self.assertTrue(any("20.0 / 5.0 = 4.0" in str(call) for call in mock_print.mock_calls))

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('builtins.print')
    def test_start_divide_by_zero(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any("Cannot divide by zero" in str(call) for call in mock_print.mock_calls))

    @patch('builtins.input', side_effect=['1', 'a', '3', '6'])
    @patch('builtins.print')
    def test_invalid_number_input(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any("Please enter a valid number!" in str(call) for call in mock_print.mock_calls))

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('builtins.print')
    def test_invalid_choice(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any("Invalid choice! Please enter 1-6." in str(call) for call in mock_print.mock_calls))

    @patch('builtins.input', side_effect=[KeyboardInterrupt])
    @patch('builtins.print')
    def test_keyboard_interrupt(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any("Goodbye!" in str(call) for call in mock_print.mock_calls))

    @patch('builtins.input', side_effect=['6'])
    @patch('builtins.print')
    def test_exit_program(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any("Thank you for using Calculator!" in str(call) for call in mock_print.mock_calls))

if __name__ == '__main__':
    unittest.main()