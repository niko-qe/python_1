import unittest
from unittest.mock import patch
import main

class TestMainTurtle(unittest.TestCase):
    @patch('turtle.forward')
    @patch('turtle.setheading')
    def test_main_turtle_movements(self, mock_setheading, mock_forward):
        # Перезапускаем или импортируем логику main
        # Так как main.py выполняет код при импорте, проверяем вызовы turtle
        self.assertEqual(mock_forward.call_count, 4)
        self.assertEqual(mock_setheading.call_count, 3)
        
        mock_forward.assert_any_call(100)
        mock_setheading.assert_any_call(90)
        mock_setheading.assert_any_call(180)
        mock_setheading.assert_any_call(270)

if __name__ == '__main__':
    unittest.main()
