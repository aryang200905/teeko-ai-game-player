# Teeko AI Game Player

This is a Python-based implementation of an AI agent that plays the board game Teeko against a human player. The AI uses the Minimax algorithm to evaluate its state and determine optimal moves. It intelligently makes decisions during both the "drop" phase and "move" phase of the game.

## Features
- **Interactive turn-based gameplay:** Play directly in the console.
- **Minimax strategy:** The AI leverages the minimax algorithm with alpha-beta pruning (and a customizable search depth) plus a custom heuristic evaluation to look ahead and choose strong moves.
- **Complete phase tracking:** The AI handles the "drop phase" (first 8 pieces) and the "move phase" exactly as specified in the rules of Teeko.

## Installation

Ensure you have Python 3 installed. You can clone the repository to run the project.

```bash
git clone <your-repo-url>
cd teeko-ai-game-player
```

## How to Play

Start the game using the Python interpreter:

```bash
python src/teeko.py
```

- When playing, follow the on-screen prompts. The AI will play as 'b' (black) or 'r' (red).
- When it's your turn in the drop phase, input your move as a coordinate (e.g., `B3`).
- In the move phase, you must type the source location and then your desired destination (e.g., `B3` to `C4`).
- First one to get four in a row (horizontally, vertically, diagonally, or a 2x2 square) wins!

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
