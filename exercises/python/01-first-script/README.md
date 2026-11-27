# 01 - Your first script

**Words to use:** interpreter, script, notebook, cell, kernel, PATH, virtual environment.

## Goal

Run a Python script from the terminal and from your editor. Find out which Python ran it. Find out how a notebook can show a result that nobody can reproduce.

## Why this matters

Most "it works on my laptop but not on yours" problems come down to which Python ran the script. Checking which one ran takes one command and can save hours. Whether you hand over a script or a notebook decides if a colleague gets the same result when they run your work.

## Background

- **Python** is the programming language. The **interpreter** is the program that reads your `.py` file and runs it, line by line.
- A **script** is a text file with Python code. You run it with one command and it runs from top to bottom.
- A **notebook** (`.ipynb`) is a document made of cells. You run cells one at a time and see the result under each cell. The **kernel** is the Python process that keeps the variables between cells.
- The module `sys` knows about the running interpreter: `sys.version` is its version and `sys.executable` is the path of the Python program that runs your script.
- **PATH** is a list of folders. When you type a command, your terminal looks in these folders to find the program.
- **uv** manages Python for you. It installs Python 3.13 and creates the `.venv` folder, a private Python environment for this repo. `uv run` always uses that environment.

All commands below work in any terminal (Terminal on macOS, a Linux shell, or PowerShell on Windows). Run them from the **repo root** (the folder `introduction-to-python`). Check where you are with `pwd`.

## Tasks

### Task 1: run a script

Run `exercises/python/01-first-script/hello.py` from the terminal:

```sh
uv run python exercises/python/01-first-script/hello.py
```

If you use VS Code, also run it with the Run button (the triangle at the top right of the editor). If VS Code asks for an interpreter, open the Command Palette (`Ctrl+Shift+P`, or `Cmd+Shift+P` on macOS), type `Python: Select Interpreter` and choose the one in `.venv`.

Change the script so that it greets you by name and prints the Python version and the path of the Python program that ran it. Compare that path with what your terminal finds on its own: `which python3` on macOS and Linux, `Get-Command python` in PowerShell. Are they the same?

```text
Hello, Ada!
Station: WS-0042
Average wind speed in km/h: 72.33333333333333
Python version: 3.13.0
Python runs from: /path/to/introduction-to-python/.venv/bin/python
```

(Your name, the exact version and the path differ. The path must point into `.venv`: `.venv/bin/python` on macOS and Linux, `.venv\Scripts\python.exe` on Windows.)

### Task 2: hidden state in a notebook

This one is much harder.

Open `exercises/python/01-first-script/first_notebook.ipynb`. Start JupyterLab from the repo root with the command below, or open the file in VS Code and select the `.venv` kernel at the top right.

```sh
uv run jupyter lab
```

Run the cells. Then get the notebook into a state where one cell shows a result that **Restart** followed by **Run All** does not give. Write in the last cell of the notebook why that happens.

Rules:

- Do not edit the code of the cell that shows the wrong result.
- Do not edit the data in the first code cell. Add a cell if you need one.

## Open question

`uv run python hello.py` starts in a fraction of a second. What happens between pressing Enter and the first line of your script running? Which part of that work does Python save for next time, and where? (Look for a folder called `__pycache__` after exercise 05.)
