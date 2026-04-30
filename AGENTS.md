# Repository Guidelines

## Project Structure & Module Organization
This repository is intentionally small. The game logic and UI live in `snake.py`, which contains the Tkinter app entrypoint and the `SnakeGame` class. The only other top-level project file today is `README.md`. There is no `tests/` directory yet; add one at the repository root if automated tests are introduced later.

## Build, Test, and Development Commands
Use Python 3 from the repository root.

- `python snake.py` - run the game locally.
- `python -m py_compile snake.py` - quick syntax check before submitting changes.
- `python -m pytest` - run tests once a `tests/` suite exists.

If `python` resolves to Python 2 on your machine, use `python3` instead.

## Coding Style & Naming Conventions
Follow the existing Python style in `snake.py`:

- 4-space indentation, no tabs.
- `snake_case` for functions, methods, variables, and module-level constants where appropriate.
- `PascalCase` for classes such as `SnakeGame`.
- Keep UI strings and gameplay constants near the top of the file unless a refactor justifies moving them.

Prefer small, direct methods over adding abstraction for a single use. Keep dependencies limited to the standard library unless there is a clear need.

## Testing Guidelines
There is no automated test suite in the current repository. For now, every change should pass:

- `python -m py_compile snake.py`
- a manual playtest covering movement, food spawn, score updates, wall collision, self-collision, and restart with `Space`

If you add tests, place them in `tests/` and name files `test_*.py`.

## Commit & Pull Request Guidelines
No `.git` history is present in this workspace, so use a simple, disciplined convention:

- Commit messages should be imperative and specific, for example: `Fix snake self-collision handling`.
- Keep commits focused on one change.
- Pull requests should describe the behavior change, list validation steps, and include screenshots or a short video for UI-visible changes.

## Agent-Specific Notes
Keep edits scoped. This project is a local desktop game, so avoid introducing network access, external services, or heavyweight frameworks for small gameplay or UI changes.
