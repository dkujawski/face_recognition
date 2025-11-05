# Contributing

Contributions are welcome and greatly appreciated—every improvement helps.

## Ways to Contribute

- **Report bugs:** open an issue at <https://github.com/ageitgey/face_recognition/issues> with details about your environment and steps to reproduce the problem.
- **Suggest enhancements:** describe the problem you want solved and outline the proposed solution. Small, focused ideas are easier to review.
- **Improve documentation:** typos, clarifications, and new examples are always appreciated.
- **Submit code:** implement fixes and features by opening a pull request.

## Local Development Setup

1. Fork the repository and clone your fork locally.
2. Ensure you have a recent Python (3.9+) and [uv](https://github.com/astral-sh/uv) installed.
3. Install the project dependencies:

   ```bash
   uv sync
   ```

   This creates a managed virtual environment in `.venv/`.

4. Create a new branch for your work:

   ```bash
    git checkout -b my-feature
   ```

5. Make your changes. Keep commits focused and include tests where possible.

6. Run the quality gate before submitting:

   ```bash
   make check
   ```

   This runs linting, type checking, and the test suite.

7. Commit and push your branch, then open a pull request.

## Pull Request Guidelines

- Include tests that cover the change. If testing is impractical, explain why in the pull request.
- Update documentation and examples to reflect the new behavior.
- Keep the pull request focused; unrelated changes make reviews harder.
- Ensure `make check` passes locally.

## Running Specific Tests

You can run an individual test module with:

```bash
uv run pytest tests/test_face_recognition.py
```

Or run a specific test case:

```bash
uv run pytest tests/test_face_recognition.py -k test_face_locations
```
