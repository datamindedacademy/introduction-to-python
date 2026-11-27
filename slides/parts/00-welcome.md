---
layout: intro
role: Platform engineer and Dataminded Academy lead
photo: /jan-vanbuel.jpg
---

# Jan <span class="dm-accent">Vanbuel</span>

<p class="mt-4">Your trainer today. I like Rust, playing the saxophone and triathlon.</p>

<!--
Introduce yourself briefly, then ask the room with a show of hands who has written scripts in another language, and who has written a little Python. That tells you how much background to give. Say clearly that the course assumes some scripting experience and focuses on what is specific to Python. Ask people to help their neighbour first while you walk around during the exercises.
-->

---
layout: default
label: Welcome
---

# <span class="dm-accent">Learning</span> in the age of AI

<p class="subtitle">AI is a multiplier of experience.</p>

<div class="eq">
  <span class="term">your experience</span><span class="op">×</span><span class="term ai">AI</span><span class="op">=</span><span class="term">what you get</span>
</div>

<p class="zero">Zero experience gives AI nothing to multiply.</p>

<div class="grid-3 mt-2">
<DmInfoCard icon="i-mdi-translate" title="Speak the language">

Know the words a specialist uses, so you can ask for exactly that

</DmInfoCard>
<DmInfoCard icon="i-mdi-scale-balance" icon-tone="navy" title="Understand the tradeoffs">

There are several ways to do it, each with a cost. You choose

</DmInfoCard>
<DmInfoCard icon="i-mdi-target" title="Ask specific questions">

A precise request gets code you can read and check, and makes AI workflows faster and cheaper

</DmInfoCard>
</div>

<style>
.subtitle { font-size: 21px; font-weight: 600; color: var(--dm-premium); margin: 0 0 4px; }
.eq { display: flex; align-items: center; justify-content: center; gap: 18px; margin-top: 8px; font-size: 26px; font-weight: 600; color: var(--dm-premium); }
.eq .term { padding: 8px 20px; border-radius: 10px; background: var(--dm-surface); }
.eq .ai { background: var(--dm-connecting); color: #fff; }
.eq .op { font-size: 30px; color: var(--dm-connecting); }
.zero { text-align: center; font-size: 19px; margin: 12px 0 6px; color: var(--dm-premium); }
</style>

<!--
This is how we see AI at Dataminded, and it is why this course exists. AI multiplies the experience you bring. With a lot of experience you get a lot back. With zero experience there is nothing to multiply: you get code you cannot read, cannot check and cannot fix. So this course is not about typing code faster than an assistant. It builds the three things the assistant cannot bring for you. First the language: the words a Python specialist uses, so your request says exactly what you want. Second the tradeoffs: script or notebook, list or dict, skip a bad row or stop. The assistant picks one silently unless you say which. Third specific questions: the next slide shows what that looks like. A precise request also makes AI workflows faster and cheaper: the assistant needs fewer rounds, reads less, and writes less that you throw away. An AI assistant is allowed the whole time, starting now. Use it to explain an error or a line you do not understand, and to show a second way so you can compare. Keep only lines you understand: you are responsible for what you run. Judge what comes back in this order: is it correct, is it readable, and only then is it fast enough. Assistants tend to over-build, so ask for less. The exercises all work without one.
-->

---
layout: default
label: Welcome
---

# This prompt will <span class="dm-accent">make sense</span> by the end of the course

<p class="prompt">Write a function `summarize_log(path: Path) -> dict` that reads a CSV log with `csv.DictReader`, converts `wind_kmh` to float, skips and counts rows that raise `ValueError`, and returns the mean and max. Use a list comprehension where it fits. Standard library only, no classes. Add a pytest test using `pytest.approx`.</p>

<style>
.prompt { font-family: monospace; font-size: 19px; line-height: 1.6; background: var(--dm-surface); border-left: 4px solid var(--dm-connecting); border-radius: 8px; padding: 18px 22px; margin-top: 16px; }
</style>

<!--
This is what a specific question looks like: what a specialist asks for. Every term in it is taught in this course: csv.DictReader, float conversion, ValueError and skipping bad rows, list comprehension, the standard library, pytest and pytest.approx, type hints and Path. Do not explain anything now. The same slide comes back in the wrap-up.
-->

---
layout: default
label: Welcome
---

# After this course you can do <span class="dm-accent">five things</span> on your own laptop

<div class="grid-3 goals">
<v-clicks>
<DmInfoCard icon="i-mdi-console" title="Run a script">

Set up Python and run a script from the terminal

</DmInfoCard>
<DmInfoCard icon="i-mdi-package-variant-closed" title="Manage a project">

A virtual environment per project, packages with uv

</DmInfoCard>
<DmInfoCard icon="i-mdi-code-braces" title="Write a program">

Functions, conditions, loops and imports

</DmInfoCard>
<DmInfoCard icon="i-mdi-bug-outline" icon-tone="navy" title="Read an error">

Find the line a traceback points to

</DmInfoCard>
<DmInfoCard icon="i-mdi-file-document-multiple-outline" icon-tone="navy" title="Automate files">

Read a folder of files and write a summary

</DmInfoCard>
</v-clicks>
</div>

<!--
These are the five things you should be able to do at the end of the course. We come back to this slide in the wrap-up and tick them off. Invite everyone to bring something from their own work: a script they want to write, a data file they struggle with, or an error they could not solve.
-->

---
layout: default
label: Welcome
---

# Check uv, then <span class="dm-accent">get the course material</span>

<div class="setup">
<div>
<p class="step">1 · uv answers</p>

```sh
uv --version
uv python list
```

</div>
<div>
<p class="step">2 · The course material is on your laptop</p>

```sh
# download the ZIP from GitHub and unpack it, or:
git clone https://github.com/datamindedacademy/introduction-to-python
cd introduction-to-python
uv sync
```

</div>
</div>

<DmBanner class="mt-4" icon="i-mdi-lifebuoy" title="Something fails?">
Do not debug alone. Call me over: setup problems are normal.
</DmBanner>

<style>
.slidev-code { font-size: 13px !important; line-height: 1.6 !important; }
.setup { display: grid; grid-template-columns: 270px 1fr; gap: 24px; margin-top: 8px; }
.setup > * { min-width: 0; }
.step { font-weight: 600; font-size: 15px; color: var(--dm-connecting); margin: 0 0 6px; }
</style>

<!--
Use this time to get every laptop to the same state. uv is the only tool you need. Check that it answers, then get the course material: download the ZIP from the GitHub page and unpack it, or clone it if you already use Git. Open a terminal in the folder and run uv sync. It downloads Python 3.13 if needed and creates the folder .venv with the packages the exercises need. Every exercise runs from this folder. Open it in the editor of your choice. VS Code with the Python extension works well. Nobody should start the content blocks with a broken setup.
-->
