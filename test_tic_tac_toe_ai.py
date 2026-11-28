"""Basic tests for the Tic-Tac-Toe AI project."""

import unittest
from tic_tac_toe_ai import (
    EMPTY, HUMAN, AI, get_winner, is_draw, best_ai_move
)


class TicTacToeTests(unittest.TestCase):
    def test_detects_human_winner(self):
        board = [HUMAN, HUMAN, HUMAN,
                 AI, EMPTY, AI,
                 EMPTY, EMPTY, EMPTY]
        self.assertEqual(get_winner(board), HUMAN)

    def test_detects_ai_winner(self):
        board = [AI, AI, AI,
                 HUMAN, EMPTY, HUMAN,
                 EMPTY, EMPTY, EMPTY]
        self.assertEqual(get_winner(board), AI)

    def test_detects_draw(self):
        board = [HUMAN, AI, HUMAN,
                 HUMAN, AI, AI,
                 AI, HUMAN, HUMAN]
        self.assertTrue(is_draw(board))

    def test_ai_takes_winning_move(self):
        board = [AI, AI, EMPTY,
                 HUMAN, HUMAN, EMPTY,
                 EMPTY, EMPTY, EMPTY]
        self.assertEqual(best_ai_move(board), 2)

    def test_ai_blocks_human_win(self):
        board = [HUMAN, HUMAN, EMPTY,
                 AI, EMPTY, EMPTY,
                 EMPTY, AI, EMPTY]
        self.assertEqual(best_ai_move(board), 2)


if __name__ == "__main__":
    unittest.main()
