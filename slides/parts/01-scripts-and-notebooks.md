---
layout: section
---

# Scripts and <span class="dm-accent">notebooks</span>

<!--
Python now runs on your laptop. Next decision: what form does your code take? Two forms dominate data work, scripts and notebooks. We compare them honestly, then pick one for this course. The first exercise comes at the end of this part.
-->

---
layout: default
label: 2 · Scripts and notebooks
---

# A script is a <span class="dm-accent">text file</span> that runs top to bottom

```python {all|1-2|4-5|7|all}
# station_summary.py
wind_kmh = 75

temperature_c = 7.0
print(f"Wind: {wind_kmh} km/h at {temperature_c} degC")

print("Done")
```

<v-click>

```text
Wind: 75 km/h at 7.0 degC
Done
```

</v-click>

<style>
.slidev-code { font-size: 17px !important; line-height: 1.5 !important; }
</style>

<!--
A script is a plain text file with the extension .py. Python reads it from the first line to the last and executes each statement in order. You can run it again tomorrow, on another machine, or from a scheduled task, and it does the same thing.
-->

---
layout: default
label: 2 · Scripts and notebooks
---

# A notebook runs code <span class="dm-accent">cell by cell</span>

<div class="nb">
  <div class="cell"><span class="in">In [1]</span><code>wind_kmh = 75</code></div>
  <div class="cell"><span class="in">In [2]</span><code>wind_kmh * 0.621371</code></div>
  <div class="out"><span class="in">Out [2]</span><code>46.602825</code></div>
  <div class="cell"><span class="in">In [3]</span><code>print(f"{wind_kmh} km/h")</code></div>
  <div class="out"><span class="in">Out</span><code>75 km/h</code></div>
</div>

<v-clicks>

- A file with the extension `.ipynb`, opened in JupyterLab (`uv run jupyter lab`) or VS Code
- You run one **cell** at a time with `Shift+Enter`, in any order
- The **kernel** is the Python process behind it. It keeps your variables between cells
- Output, tables and plots are saved in the file, next to the code

</v-clicks>

<style>
.nb { display: flex; flex-direction: column; gap: 6px; margin-bottom: 12px; }
.nb .cell, .nb .out { display: flex; align-items: center; gap: 14px; padding: 7px 14px; border-radius: 8px; }
.nb .cell { background: var(--dm-surface); border-left: 4px solid var(--dm-connecting); }
.nb .out { padding-left: 18px; }
.nb .in { width: 60px; font-size: 13px; color: var(--dm-connecting); font-family: monospace; }
.nb code { background: none !important; font-size: 16px; color: var(--dm-premium); }
</style>

<!--
The second form. A notebook is one file made of cells. You type code in a cell, run it, and the result appears directly below it. Then you write the next cell. The kernel is a Python process that stays alive in the background and remembers every variable, so cell 2 can use what cell 1 defined. That is a way of working where you try something, look, and try the next thing. The file stores the code and the output together, including tables and plots, which makes a notebook good for showing results. The numbers between the brackets count the order in which you ran the cells. Remember that detail for the slide after the next one.
-->

---
layout: default
label: 2 · Scripts and notebooks
---

# Scripts repeat, <span class="dm-accent">notebooks</span> explore

<DmComparison
  class="mt-4"
  :rows="['Runs', 'Great for', 'Weak at', 'Comparing versions']"
  :cols="['Script (.py)', 'Notebook (.ipynb)']"
>
  <template #r0c0>Start to finish, every time, on demand or scheduled</template>
  <template #r0c1>Cell by cell, in any order you click</template>

  <template #r1c0>Automation, reusable tools, anything others run</template>
  <template #r1c1>Exploring data, plotting, explaining results</template>

  <template #r2c0>Slow feedback when exploring</template>
  <template #r2c1>Repeatability and testing</template>

  <template #r3c0>Clean text, easy to compare versions</template>
  <template #r3c1>JSON with embedded output, noisy differences</template>
</DmComparison>

<!--
Neither is better in general, they serve different jobs. This is the first tradeoff of the course, and the pattern for all of them: an AI assistant will happily produce either form, so you have to know which one the job needs and say so. Scripts win when the result must be repeatable and shareable. Notebooks win when you are still figuring out what the data looks like. The last row matters once you keep versions of your work, for example in Git: a script diff shows exactly the lines you changed, a notebook diff is full of output blobs.
-->

---
layout: default
label: 2 · Scripts and notebooks
---

# A notebook has <span class="dm-accent">hidden state</span>

<div class="nb">
  <div class="cell"><span class="in">In [1]</span><code>limit_kmh = 90</code></div>
  <div class="cell ghost"><span class="in">In [2]</span><code>limit_kmh = 60</code><span class="tag">ran, then deleted</span></div>
  <div class="cell"><span class="in">In [3]</span><code>print(limit_kmh)</code></div>
  <div class="out"><span class="in">Out</span><code>60</code><span class="tag warn">not 90</span></div>
</div>

<v-clicks>

- The **kernel** remembers every cell you ran, also the one you deleted. That memory is the **hidden state**
- Cell 3 prints a value that appears nowhere in the visible code
- A colleague runs the notebook top to bottom and gets a different answer: it is not **reproducible**
- Restart the kernel and run all cells before you trust a result

</v-clicks>

<style>
.slidev-code { font-size: 17px !important; line-height: 1.5 !important; }
.nb { display: flex; flex-direction: column; gap: 6px; margin-bottom: 12px; }
.nb .cell, .nb .out { display: flex; align-items: center; gap: 14px; padding: 7px 14px; border-radius: 8px; }
.nb .cell { background: var(--dm-surface); border-left: 4px solid var(--dm-connecting); }
.nb .ghost { background: none; border: 2px dashed #b9b3e6; opacity: 0.6; }
.nb .ghost code { text-decoration: line-through; }
.nb .out { padding-left: 18px; }
.nb .in { width: 52px; font-size: 13px; color: var(--dm-connecting); font-family: monospace; }
.nb code { background: none !important; font-size: 16px; color: var(--dm-premium); }
.nb .tag { margin-left: auto; font-size: 12px; color: var(--dm-premium); }
.nb .warn { color: #fff; background: var(--dm-connecting); padding: 2px 10px; border-radius: 99px; }
</style>

<!--
The kernel remembers variables from every cell you ran, in the order you ran them, not the order on the page. That memory is called the hidden state of the notebook: it decides the result, and you cannot see it on the page. Here cell 2 was run and then deleted, so the kernel still holds 60. After an hour of exploring, the notebook on screen and the memory in the kernel can disagree. A script cannot do this to you, because it always starts from a clean process, which is what makes its result reproducible. The habit that protects you in notebooks: restart the kernel and run all cells before you trust a result. Rule of thumb: explore in a notebook, and once you would run it twice, move it into a script. We work with scripts in this course. Notebooks come back when you analyse data, for example in the Data Analysis with Python course.
-->

---
layout: statement
---

# Exercise 01: <span class="dm-accent">First script</span>

`exercises/python/01-first-script`

<p class="words"><b>Words you can now use</b> script · notebook · cell · kernel · hidden state · reproducible · interpreter · CPython · terminal · PATH · working folder · uv run</p>

<style>
.words { font-size: 15px; opacity: 0.9; margin-top: 14px; }
.words b { margin-right: 8px; }
</style>

<!--
Everyone runs a script from the terminal (and from their editor if they like), and changes it. I walk around, and any PATH or interpreter problem is exactly what we want to catch now.
-->
