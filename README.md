# Python Practice & Coursework

A structured collection of Python exercises, coursework, and practice programs maintained by **Nirav Vala** (`codebynv`).

This repository documents hands-on learning across core Python fundamentals, data structures, object-oriented programming, file handling, exception handling, and small practice projects.

## Repository Structure

- `Programs/Unit-1/` - Python basics, operators, control flow, and introductory scripts
- `Programs/Unit-2/` - Data structures and functions (lists, tuples, sets, dictionaries, strings)
- `Programs/Unit-3/` - OOP, modules, file handling, and exception handling
- `Programs/Unit-4/` - Advanced Python topics and notebooks
- `Programs/Unit-5/` - Additional advanced exercises/notebooks
- `Home Work/` - Practice programs and list exercises
- `Assignment/` - Course assignment/reference documents
- `docs/` - Supporting notes and guides
- `tests/` - Automated smoke/unit tests for selected reusable scripts

## Requirements

- Python 3.10+ (tested with Python 3.13)
- `pip` for installing development tools

## Setup

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

## Run Tests

```bash
python -m pytest -q
```

## Lint

```bash
python -m ruff check .
```

## Notes

- Many files in `Programs/` and `Home Work/` are learning exercises and may be interactive (they prompt for input).
- Scripts that are intended to be reusable expose functions and use a `if __name__ == "__main__":` guard.
- Course documents (`.pdf`, `.docx`, `.pptx`, `.xlsx`, `.ipynb`) are kept as learning artifacts.

## Maintenance

- No secrets or credentials should be committed.
- OS/editor junk and dependency folders are ignored via `.gitignore`.

## Daily maintenance

- Keep interactive coursework scripts separate from reusable modules.
- Add or update smoke tests when a reusable script gains a new behavior.
- Run `python -m pytest -q` and `python -m ruff check .` before treating a change as verified.

## Daily practice workflow

Use this repository as a progression log rather than running every script as one program:

1. Pick one unit or topic folder and run a small group of related exercises.
2. Check input handling and boundary cases, not only the sample input.
3. For reusable logic, move it into a function and keep interactive execution behind `if __name__ == "__main__":`.
4. Run `python -m pytest -q` after changing reusable scripts, then run `python -m ruff check .` to catch style and basic correctness issues.
5. Update the relevant notes when a solution or folder structure changes.

## Exercise review checklist

For each new exercise, include a clear problem statement, representative input, expected output, and at least one boundary case. Prefer small functions for reusable logic, validate user input before conversion, and keep interactive prompts inside the executable entry point. Run the test suite and linter after changing shared code.

## Reliable command-line exercise design

When turning a learning exercise into a reusable command-line script:

- Keep calculation or transformation logic in functions that can be imported without prompting for input.
- Parse and validate user input at the command-line boundary, then pass typed values into the reusable logic.
- Handle empty input, malformed values, and boundary values explicitly.
- Keep file paths configurable instead of depending on the current working directory.
- Add focused tests for the reusable function and keep interactive examples runnable as standalone scripts.

## Python learning progression review

When adding a new practice topic, keep the learning sequence visible:

- Start with a small example that demonstrates the core syntax or data structure.
- Add one variation that changes an input or boundary condition.
- Explain the expected output and the reason behind it.
- Convert reusable logic into a function before expanding the exercise.
- Add a test for the important behavior so later refactoring does not silently change the result.

## Python debugging routine

When a script behaves unexpectedly, reduce the issue to the smallest reproducible input. Inspect types and intermediate values, check boundary cases, and only then change the implementation; keep the failing example as a regression check.

## Unit test design notes

Write tests around observable behavior rather than implementation details. Cover a normal input, an empty or invalid input, and an important boundary value; keep each test independent so one failure does not affect later cases.

## Dependency and environment notes

Document the Python version and required packages for each runnable exercise. Prefer a reproducible dependency file, avoid machine-specific absolute paths, and verify setup instructions in a clean virtual environment.

## Function design and reuse checklist

When turning repeated code into a function:

- Give the function one clearly stated responsibility.
- Pass changing values as parameters instead of relying on hidden global state.
- Return computed results when callers need to use them; reserve printing for presentation.
- Choose names that describe the action or returned value.
- Document assumptions for optional arguments and mutable inputs.
- Test normal, boundary, and invalid inputs independently.

## Debugging with minimal reproducible examples

When a Python exercise behaves unexpectedly:

- Reduce the input to the smallest case that still reproduces the issue.
- Identify the expected output before changing the implementation.
- Inspect intermediate values at the point where behavior diverges.
- Check types and boundary conditions before rewriting the algorithm.
- Change one cause at a time and rerun the same example.
- Keep the reproducing input with the exercise so the fix can be checked later.


## Pytest Fixture Design

Use fixtures to provide repeatable setup for tests that share input data or resources. Keep fixtures small and focused, choose an appropriate scope, and isolate tests from external state. Prefer testing observable behavior and edge cases over duplicating implementation details in assertions.


## Structured Logging Guidelines

Use the standard logging module instead of scattered diagnostic prints in reusable scripts. Include useful context such as operation, record identifier, and exception details, while avoiding secrets or unnecessary personal data. Choose log levels consistently and keep messages actionable for debugging.


## Environment Configuration

Keep environment-specific settings outside reusable source code and load them through a clearly defined configuration layer. Provide safe defaults for local development, validate required values at startup, and never commit credentials or tokens. Document the expected variable names and provide an example file containing placeholders only.
