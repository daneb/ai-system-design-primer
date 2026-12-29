# Labs

Each lab answers one design question from a section with a small simulation or calculation you can
run in seconds. No model calls, no API keys, no network. The list of labs, with their questions, is
in the [main README](../README.md#labs).

## Run them

Get the repository first. A lab isn't a single file: some read data beside the script, and the ones
that draw a chart share `labs/chart.py`.

```sh
git clone https://github.com/daneb/ai-system-design-primer.git
cd ai-system-design-primer
python3 labs/4.6-coding-agent/review_capacity.py        # one lab, standard library only
```

The labs that use numpy, and every chart, need the pinned packages and Python 3.12 or newer:

```sh
python3 -m venv .venv && .venv/bin/pip install -r labs/requirements.txt
.venv/bin/python scripts/primer.py labs                  # every lab, as CI runs them
```

On Windows, use `py` for `python3`, and `.venv\Scripts\python` and `.venv\Scripts\pip` for the `.venv/bin`
paths.

On the [website](https://daneb.github.io/ai-system-design-primer/labs/index.html), each lab page shows its script,
data files and these steps. The site build adds them from this folder (`website/hooks.py`), so don't
paste code into a lab's README.

Twenty labs need only the standard library. Fifteen need numpy. matplotlib only draws the
`result.svg` charts; without it a lab still prints its tables and says the chart was skipped.

`primer.py labs` fails if a lab exits with an error or a chart is missing. It warns when a number in a
README's result table no longer appears in the lab's output, which usually means the README is stale.
CI also fails if running the labs changes a committed chart.

## Rules every lab follows

- **One question, tied to a section.** The README links the section, and the section links the lab,
  usually from its Example.
- **Prediction before the run.** Write it down first and never edit it afterwards. Report what happened,
  including when the prediction was wrong.
- **Deterministic.** Seed every random number generator. Don't read anything that changes, such as
  the primer's live pages; freeze inputs in a file next to the script, as Lab 0.1 does with
  `corpus.txt`.
- **Standard library first.** Use numpy only when it makes the code much clearer or faster.
- **Assumptions in the open.** Every input number is named in the script and in the README set-up,
  with where it came from: a section, a source, or "assumed".
- **Results in the README match the script.** After changing a lab, re-run it, paste the new tables
  and update the "run" date.
- **One chart at most,** for a numeric sweep, drawn with `labs/chart.py` (see STYLE.md, Lab charts).
  Comparisons of named options stay as tables.

## Add a lab

1. Copy [templates/lab.md](../templates/lab.md) to `labs/<id>-<slug>/README.md` and fill in the
   question and the prediction before writing any code.
2. Write the script in the same folder. Print Markdown tables, so the output can be pasted straight
   into the README.
3. Run it, fill in the Result and What it shows, and add exercises.
4. Link the lab from its section, add a row to the Labs table in the main README, then run
   `python3 scripts/primer.py labs`.

## Pinned versions

[requirements.txt](requirements.txt) pins numpy and matplotlib. Same versions mean the same random
draws and byte-identical charts on every machine. `labs/chart.py` lays out text with DejaVu Sans,
which ships with matplotlib, for the same reason. When you raise a pinned version, re-run every lab
and expect to update some charts and, rarely, a number.
