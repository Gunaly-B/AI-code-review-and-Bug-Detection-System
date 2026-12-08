import unittest
from analyzer import review_code

class TestAnalyzer(unittest.TestCase):
    def test_division_by_zero(self):
        result = review_code('answer = 10 / 0')
        self.assertTrue(any(x['title'] == 'Division by zero' for x in result['issues']))
    def test_eval(self):
        result = review_code("x = eval('1 + 1')")
        self.assertTrue(any(x['title'] == 'Use of eval()' for x in result['issues']))
    def test_syntax_error(self):
        result = review_code('if True print(1)')
        self.assertIsNotNone(result['syntax_error'])

if __name__ == '__main__':
    unittest.main()
