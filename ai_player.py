# Tic-Tac-Toe AI (Minimax Algorithm)

A clean Python implementation of an unbeatable **Tic-Tac-Toe** AI using the **Minimax** search algorithm with alpha-beta pruning.

## How It Works
- The game board is represented as a 9-element list (`0` to `8`).
- The AI evaluates all possible future board states recursively using **Minimax**:
  - Maximizing player (`O` / AI) looks for moves that lead to a win (`+10 - depth`).
  - Minimizing player (`X` / Human) is assumed to play optimally to minimize the score (`-10 + depth`).
- Depth adjustment encourages faster wins and delays losses.

## Project Structure
- `ai_player.py` — Core game logic and Minimax AI decision engine.
- `play.py` — Command-line interface to play against the AI or run automated test games.
- `requirements.txt` — Dependency list (uses Python standard library).

## Running the Project
```bash
python play.py
