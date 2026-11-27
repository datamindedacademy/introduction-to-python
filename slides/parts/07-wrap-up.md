---
layout: default
label: Wrap-up
---

# You can now do <span class="dm-accent">all five things</span>

<div class="grid-3">
<DmInfoCard icon="i-mdi-check-bold" title="Run a script">

From the terminal and your editor

</DmInfoCard>
<DmInfoCard icon="i-mdi-check-bold" title="Manage a project">

A .venv per project with uv

</DmInfoCard>
<DmInfoCard icon="i-mdi-check-bold" title="Write a program">

Functions, loops, imports

</DmInfoCard>
<DmInfoCard icon="i-mdi-check-bold" icon-tone="navy" title="Read an error">

Find the line in a traceback

</DmInfoCard>
<DmInfoCard icon="i-mdi-check-bold" icon-tone="navy" title="Automate files">

Read files, write a summary

</DmInfoCard>
</div>

<p class="note">You now have the <b>vocabulary</b> and the tradeoffs to direct an AI assistant and review what it writes.</p>

<!--
Go through the list and ask for a show of hands for each item. This is the end level promised for the course. If a point gets few hands, point to the exercise that covers it. Close the loop with the opening question: AI can write the code, but you now have the words to ask for the right thing and the understanding to judge what comes back.
-->

---
layout: default
label: Wrap-up
---

# Read this prompt <span class="dm-accent">again</span>

<p class="prompt">Write a function `summarize_log(path: Path) -> dict` that reads a CSV log with `csv.DictReader`, converts `wind_kmh` to float, skips and counts rows that raise `ValueError`, and returns the mean and max. Use a list comprehension where it fits. Standard library only, no classes. Add a pytest test using `pytest.approx`.</p>

<style>
.prompt { font-family: monospace; font-size: 19px; line-height: 1.6; background: var(--dm-surface); border-left: 4px solid var(--dm-connecting); border-radius: 8px; padding: 18px 22px; margin-top: 16px; }
</style>

<!--
This is the prompt from the start of the course. Ask the room which terms they could not explain then and can now. Any term that is still unclear is a question for now, while we are all here.
-->

---
layout: default
label: Wrap-up
---

# Keep <span class="dm-accent">going</span> on your own

<DmColumns class="mt-2">
<DmColumn header="Practice" tone="navy">

- Redo the exercises you found hard
- Try the third task of each exercise
- Write one script for a task from your own work

</DmColumn>
<DmColumn header="Read more" tone="plain" divider>

- Python tutorial (`docs.python.org/3/tutorial`)
- uv docs (`docs.astral.sh/uv`)
- pytest docs (`docs.pytest.org`)

</DmColumn>
<DmColumn header="Next courses" tone="violet" divider>

- Data Analysis with Python: pandas, scikit-learn and SciPy
- Introduction to Git for Version Control: share your scripts

</DmColumn>
</DmColumns>

<!--
The best practice is a real task: a file you process by hand every week, or a calculation you now do in a spreadsheet. The third task of each exercise is meant to be hard, so it is a good way to keep practising. Two courses follow on naturally. Data Analysis with Python works with tables of data in pandas, fits models with scikit-learn and SciPy, and uses weather data as well. Introduction to Git for Version Control teaches how to keep the history of your scripts and work on them with others.
-->

---
layout: default
label: Wrap-up
---

# More from <span class="dm-accent">Dataminded Academy</span>

<div class="grid-3 mt-2 more">
<DmInfoCard icon="i-mdi-docker" title="Containerization with Docker">

Pack a script with its Python and packages, so it runs the same anywhere

<a href="https://github.com/datamindedacademy/containerization_with_docker">github.com/datamindedacademy/<br/>containerization_with_docker</a>

</DmInfoCard>
<DmInfoCard icon="i-mdi-calendar-clock" icon-tone="navy" title="Orchestration with Airflow">

Run scripts on a schedule, in order, with retries and alerts

<a href="https://github.com/datamindedacademy/workflows_with_airflow">github.com/datamindedacademy/<br/>workflows_with_airflow</a>

</DmInfoCard>
<DmInfoCard icon="i-mdi-table-large" title="Polars and PySpark">

Data frames for large logs: Polars on one machine, PySpark on a cluster

<a href="https://github.com/datamindedacademy/dataframe-of-mind">github.com/datamindedacademy/<br/>dataframe-of-mind</a>

</DmInfoCard>
</div>

<style>
.more a { font-family: monospace; font-size: 11.5px; color: var(--dm-connecting); line-height: 1.5; }
</style>

<!--
For after this course. These are other Dataminded Academy courses, and the material is in public repositories you can work through on your own. Docker is the next step after uv: a container packs the script, the Python version and the packages into one thing that runs the same on a server as on your laptop. Airflow is for when a script has to run every night, after another one, with a retry and an alert when it fails. Polars and PySpark are both for data frames, tables of data like the ones in pandas: Polars when the data still fits on one machine but pandas gets slow, PySpark when it needs a cluster. One repository, dataframe-of-mind, covers the two side by side.
-->

---
layout: thanks
---

# Thank <span class="dm-accent">you</span>

<!--
Thank the group and tell them where to find the slides and exercises.
-->
