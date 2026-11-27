# Introduction to Python

[![Dataminded Academy](https://raw.githubusercontent.com/datamindedacademy/branding/main/assets/badge.svg)](https://github.com/datamindedacademy)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/datamindedacademy/introduction-to-python)

Course material for the Dataminded Academy course *Introduction to Python*: your
development environment and the programming fundamentals.

The course assumes some experience with scripting or programming in another language,
for example Excel macros, MATLAB, R or a shell. You do not need to know Python. After
this course you can:

- Install Python with uv and run a script from the terminal.
- Create a virtual environment per project and install packages with uv.
- Write a script with functions, conditionals and loops, and import a module into it.
- Read a stack trace and find the error it points to.
- Automate a repetitive task with a script that reads and writes files.

You may use an AI assistant throughout. Make sure that you understand everything it
writes or proposes (i.e. don't become a *meat proxy*).

## What is in this repository

| Path | What it is |
| --- | --- |
| [`exercises/python/`](exercises/python/) | Exercises, one folder per topic |
| [`solutions/python/`](solutions/python/) | Reference solutions. Try the exercise first. |
| [`slides/`](slides/) | The slide deck |
| [`tests/`](tests/) | Tests for the solutions |

## Getting started

You only need [uv](https://docs.astral.sh/uv/getting-started/installation/). It works
on Windows, macOS and Linux, and installs Python for you. Any text editor works.
[VS Code](https://code.visualstudio.com/) with the Python extension is a good choice.

1. Get the course material. Download it as a ZIP from the green *Code* button on
   GitHub and unpack it, or clone it if you have Git:

   ```sh
   git clone https://github.com/datamindedacademy/introduction-to-python
   ```

2. Open a terminal in the folder `introduction-to-python` and run:

   ```sh
   uv sync
   uv run python exercises/python/01-first-script/hello.py
   ```

`uv sync` installs Python 3.13 if needed and creates `.venv`, with the packages the
exercises use. Start with [`exercises/python/`](exercises/python/).

If your laptop setup does not work in time, use the Codespaces button at the top. It
opens the same tools in the browser.
