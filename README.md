# Connect Four

A classic Connect Four game built in Python, featuring both a console and a graphical (Tkinter) interface. Play against a computer opponent that uses a heuristic strategy to challenge you.

## Features
- **Human vs Computer** gameplay on a 6x7 board
- **Console UI** - text-based interface with input validation
- **GUI** - Tkinter-based interface with visual board (red/yellow pieces)
- **Computer AI** - wins when possible, blocks opponent threats, and falls back to strategic moves
- **Win detection** - horizontal, vertical, and diagonal checks
- **Draw detection** - recognizes when the board is full

## Project Structure
```
connect_four/     # Entry point
domain/           # Board class - game state and logic
service/          # GameService - game flow, AI strategy
UI/               # Console-based interface
gui.py            # Tkinter graphical interface
tests/            # Unit tests
```

## How to Run
**Console version:**
```bash
python UI/main.py
```

**GUI version:**
```bash
python gui.py
```

## Architecture
The project follows a layered architecture with separation of concerns:
- **Domain layer** - board representation and core game rules
- **Service layer** - game orchestration and computer AI logic
- **UI layer** - two interchangeable interfaces (console and GUI) built on the same service layer
