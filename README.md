# Tic-Tac-Toe AI (Minimax)

**CodSoft AI Internship — Task 2**

## Project overview
This is a terminal-based Tic-Tac-Toe game. The player uses **X** and the computer uses **O**. The computer chooses its moves using the **Minimax algorithm**, which searches possible future moves and selects an optimal move.

## Requirements
- Python 3
- No external libraries are required

## How to run
1. Download or clone this project.
2. Open a terminal in the project folder.
3. Run:

```bash
python tic_tac_toe_ai.py
```

On some systems, use `python3` instead of `python`.

## How to play
- You are X; the AI is O.
- Enter a number from 1 to 9 to choose a square.
- The board positions are:

```text
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

## Algorithm
Minimax recursively explores available moves:
- The AI (O) tries to maximize the score.
- The human (X) is assumed to minimize the score.
- AI win = +1, human win = -1, draw = 0.

Because the game has a small number of possible states, Minimax can search the game tree without needing an external AI library.

## Files
- `tic_tac_toe_ai.py` — game and Minimax implementation
- `test_tic_tac_toe_ai.py` — basic automated checks
- `DEMO_VIDEO_SCRIPT.md` — suggested explanation for a short project video

## Limitations and possible improvements
This is a simple command-line version. It could be extended with a graphical interface, difficulty levels, or Alpha-Beta pruning.
