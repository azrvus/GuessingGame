"""Regression tests for the terminal game; no interactive input required."""
import contextlib
import io
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch


class GuessingGameTests(unittest.TestCase):
    def play(self, answer, inputs):
        output = io.StringIO()
        with patch("random.randint", return_value=answer), \
                patch("builtins.input", side_effect=inputs), \
                contextlib.redirect_stdout(output):
            runpy.run_path(str(Path(__file__).with_name("Guessing.py")))
        return output.getvalue()

    def test_first_guess_win(self):
        self.assertIn("You guessed it in 1 guess!", self.play(5, ["5"]))

    def test_hints_and_multiple_guesses(self):
        self.assertEqual(
            self.play(5, ["3", "8", "5"]).splitlines(),
            ["Too low! Try again.", "Too high! Try again.",
             "You guessed it in 3 guesses!"],
        )

    def test_invalid_input_does_not_increase_count(self):
        output = self.play(5, ["hello", "1.5", "0", "11", "5"])
        self.assertEqual(output.count("Please enter a whole number."), 2)
        self.assertEqual(output.count("Please enter a number from 1 to 10."), 2)
        self.assertIn("You guessed it in 1 guess!", output)

    def test_both_boundaries_are_valid(self):
        for answer in (1, 10):
            with self.subTest(answer=answer):
                self.assertEqual(
                    self.play(answer, [str(answer)]).strip(),
                    "You guessed it in 1 guess!",
                )

    def test_closed_or_interrupted_input_exits_without_a_win(self):
        for interruption in (EOFError(), KeyboardInterrupt()):
            with self.subTest(interruption=type(interruption).__name__):
                output = self.play(5, ["3", interruption])
                self.assertIn("Too low! Try again.", output)
                self.assertIn("Thanks for playing!", output)
                self.assertNotIn("You guessed it", output)


if __name__ == "__main__":
    unittest.main()
