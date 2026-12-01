# Evaluating AI Agents on Structural Reasoning

To prevent benchmark leakage, this repository publishes only summary statistics and figures from the original evaluation. To request access to the original task and evaluation materials, email me at [wangqian01222026@gmail.com](mailto:wangqian01222026@gmail.com).

How often can an AI agent draw a chemically plausible conclusion when its structural input contains an inconsistency? This pilot used one held-out structural biology task, with the same tool access and turn budget across 11 models. Each attempt had to return a structured answer, and it passed only if every required field satisfied its scoring rule.

Six of 33 attempts passed. One incorrect interpretation accounted for 22 of the 27 unsuccessful attempts. Each model had three attempts on the same task, so the counts describe that run under that setup.

![Pilot summary. Six passed, 22 shared a recurring error, two returned other incorrect answers, and three returned no gradable answer. Opus 5 passed 3/3. GPT-5.5, Grok 4.5, and Opus 4.8 passed 1/3 each. Seven other models passed 0/3.](pilot-summary.png)

[View the six figures from the original evaluation](figures/). The plots retain the recorded results, with task identifiers and task-specific labels removed or generalized.

The pilot chart uses per-model pass totals and overall outcome counts from the recorded run. Model names are the recorded display labels. The scoring script uses a fictional warehouse example with hand-authored responses to show how field checks, missing answers, infrastructure errors, and repeated attempts flow into the summary. The original benchmark task and grading artifacts are held out.

### Run the scoring example

With Python 3.10 or newer:

```sh
python3 eval_demo.py synthetic_fixture.json
```

The scorer supports exact fields and numerical fields with absolute tolerances. An incorrect response or a missing gradable answer counts as a scored attempt. Infrastructure errors get a separate count. The report includes a 95% Wilson interval for each model in the synthetic example.

### Rebuild the pilot figure

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-plot.txt
python plot_pilot.py
```

`pilot_aggregate.json` holds the counts shown in the figure.
