# Project Plan and Log

CIS 4930/6549 AI for Integrated Sensing and Communication, USF, Fall 2026. Solo project.

## Research questions
1. How much CSI (subcarriers, antennas, time steps) does WiFi sign language recognition need?
2. Does a model trained in the lab work in a home?

## Experiments
* Baseline: full CSI, lab data, 80/20 stratified split.
* Subcarriers: 30, 15, 8, 4, 2
* Antennas: 3, 2, 1
* Time steps: 200, 100, 50, 25
* Generalization: train lab, test home vs train home, test home.
* Metrics: accuracy, macro F1, input size, params, training time.
* Target: smallest config within 5 points of full CSI accuracy.

## Timeline
* Week 1: read SignFi paper, ISAC background, load data
* Week 2: baseline CNN on full CSI
* Weeks 3 to 4: budget sweeps, lab to home test
* Weeks 5 to 6: plots, report, presentation

## Log
* 2026-10-30: Picked topic, wrote proposal, built starter notebook.
* 2026-11-08: Added automatic download from Box into Colab (lab 1.44 GB, home 1.37 GB saved to Drive).
* 2026-11-08: Baseline on real data: 92.21% accuracy, macro F1 0.914, 130,164 params, 93 s on a T4.
* 2026-11-08: Budget sweep (seed 0): subcarriers 30/15/8/4/2 = 92.2/92.1/93.5/94.8/96.4%; antennas 2/1 = 70.6/84.8%; time steps 100/50/25 = 90.1/85.3/79.2%.
* 2026-11-08: Lab to home: train lab, test home = 0.72% (chance 0.36%); train home, test home = 89.5%.
* 2026-11-13: Milestone check in submitted.
* 2026-11-30: Final presentation deck built.
* 2026-12-02: Final report written (ACM format). Real Colab notebook with outputs and result CSVs added.

## Open items
* Confirm labels align between the lab and home files. (Downlink trace confirmed: loader picked csid_home.)
* Repeat sweeps with 3 seeds for error bars.
* Test every single antenna and antenna pair.
* Test combined budgets (for example 2 subcarriers with 100 time steps).
* Few shot adaptation: lab model plus k = 1, 2, 5 home samples per class.
