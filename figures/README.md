# Evaluation results

These figures come from the original pilot on one held-out task with 11 models and three attempts per model. The plots preserve the recorded values and model labels. Task identifiers, specific failure labels, and field names have been removed or generalized.

1. [Pass rate by model](#1-pass-rate-by-model)
2. [Attempt outcomes](#2-attempt-outcomes)
3. [Tool-call turns](#3-tool-call-turns)
4. [Wall-clock time](#4-wall-clock-time)
5. [Token usage](#5-token-usage)
6. [Field correctness](#6-field-correctness)

## 1. Pass rate by model

Each point shows the observed pass rate and its 95% Wilson interval. Each model has three attempts.

![Pass rates and Wilson intervals by model](01-pass-rate.png)

## 2. Attempt outcomes

Each bar shows one model’s three attempts. Across all models, six passed, 22 shared a recurring error, two returned other incorrect answers, and three returned no gradable answer.

![Attempt outcome counts by model](02-attempt-outcomes.png)

## 3. Tool-call turns

Each dot is one attempt. Filled dots indicate passes. The black mark is the median.

![Tool-call turns per attempt by model](03-tool-call-turns.png)

## 4. Wall-clock time

Time is measured per attempt under the recorded setup.

![Wall-clock time in seconds per attempt by model](04-wall-clock-time.png)

## 5. Token usage

The horizontal axis shows input plus output tokens per attempt on a logarithmic scale.

![Input and output tokens per attempt by model](05-token-usage.png)

## 6. Field correctness

Each cell shows the share of attempts satisfying that field’s scoring rule. Letters stand in for the original field names.

![Correctness across six anonymized fields for each model](06-field-correctness.png)
