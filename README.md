# Python Pinball Game

A clean, well-structured, Turtle-based Pinball game. Built to be educational and easy to extend.

## Features
- Single paddle controlled by arrow keys (← →)
- Bouncing ball with random initial heading
- Score increases on every successful hit
- Game over when the ball misses the paddle
- Modular `src/` layout with tests and config

## Requirements
- Python 3.9+
- `turtle` is part of the Python standard library (on Windows/macOS). On some Linux distros you may need `python3-tk`.

## Run
```bash
python -m pinball
# or
python -m pinball --speed 7 --width 800 --height 600
```

## Project Layout
```
pinball/
├─ src/
│  └─ pinball/
│     ├─ __init__.py
│     ├─ __main__.py
│     ├─ config.py
│     ├─ objects.py
│     ├─ game.py
│     └─ utils.py
├─ tests/
│  └─ test_smoke.py
├─ README.md
├─ pyproject.toml
├─ LICENSE
├─ .editorconfig
└─ .gitignore
```

## Controls
- **Left Arrow**: move paddle left
- **Right Arrow**: move paddle right
- **Q**: quit

## Notes
- Frame timing, speeds, and dimensions are configurable via CLI flags or `GameConfig`.
- The Turtle window is created only when running the module (safe to import in tests).

## License
MIT © 2025 Mobin Yousefi
