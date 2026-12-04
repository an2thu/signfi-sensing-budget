# How Much CSI Does WiFi Sign Language Recognition Need?
### A Sensing Budget Study on SignFi

Final project for CIS 4930/6549 AI for Integrated Sensing and Communication (ISAC), University of South Florida, Fall 2026.
By Ananthu Rajeev.

WiFi channel state information (CSI) changes when people move near a link, so the same packets that carry data can also sense gestures. This project uses the public [SignFi](https://yongsen.github.io/SignFi/) dataset (276 American Sign Language words, Intel 5300 CSI with 30 subcarriers, 3 antennas, 200 time samples). It trains a small CNN on full CSI, retrains it with fewer subcarriers, antennas, or time samples to see how little CSI is needed, and tests whether a lab trained model works in a home.

![Budget sweeps](figures/budget_sweeps.png)

## Main results (lab test set, seed 0)

| Budget | Input values | Accuracy |
|---|---|---|
| Full CSI (30 subcarriers, 3 antennas, 200 steps) | 36,000 | 92.2% |
| 15 / 8 / 4 / 2 subcarriers | 18,000 / 9,600 / 4,800 / 2,400 | 92.1 / 93.5 / 94.8 / **96.4%** |
| 2 / 1 antennas | 24,000 / 12,000 | 70.6 / 84.8% |
| 100 / 50 / 25 time steps | 18,000 / 9,000 / 4,500 | 90.1 / 85.3 / 79.2% |
| Train lab, test home | 36,000 | 0.72% (chance 0.36%) |
| Train home, test home | 36,000 | 89.5% |

**Which subcarriers?** A follow up (`results/subcarrier_choice.csv`) shows that keeping the low edge subcarrier (group 0, subcarrier -28) is what matters: any choice that includes it scores 94 to 97%, while pairs without it score 88 to 92%.

**Takeaways:** subcarriers are redundant (2 of 30 is enough, and accuracy even goes up, as long as group 0 is kept), time resolution matters, the antenna result is non monotonic and still unresolved, and moving from the lab to a home breaks the model completely. Full discussion is in the report.

## Repository layout

| Path | Contents |
|---|---|
| `notebook/SignFi_ISAC_Project.ipynb` | Full pipeline for Google Colab, with outputs from the runs used in the report: data download, loading, preprocessing (amplitude + sanitized phase), sensing budget operator, CNN, budget sweeps, lab to home test |
| `report/` | Final report source in ACM sigconf LaTeX (`main.tex`, `abstract.tex`, `content.tex`, `refs.bib`, figures) and a preview PDF |
| `figures/` | Report figures and `make_figures.py`, which rebuilds them |
| `results/budget_sweep.csv`, `results/generalization.csv`, `results/subcarrier_choice.csv` | Raw results from the notebook runs (accuracy, macro F1, params, training time) |
| `docs/project_plan.md` | Research questions, timeline, progress log, open items |

## How to reproduce

1. Open `notebook/SignFi_ISAC_Project.ipynb` in Google Colab and choose **Runtime > Change runtime type > T4 GPU**.
2. Run section 0 to download `dataset_lab_276_dl.mat` (1.44 GB) and `dataset_home_276.mat` (1.37 GB) into `MyDrive/SignFi`. If the automatic download fails, get them from the [SignFi page](https://yongsen.github.io/SignFi/) and put them there yourself. The data files are not stored in this repo.
3. Run sections 1 to 7 in order. The baseline takes about 90 seconds and the whole sweep fits in one free Colab session. Results are saved to Drive after each configuration, so a disconnected session picks up where it stopped.
4. Run `python figures/make_figures.py` to rebuild the figures.

To build the report, upload the `report/` folder to Overleaf and compile `main.tex`.

## Requirements

Python 3, PyTorch, NumPy, SciPy, scikit-learn, pandas, matplotlib, and mat73. Everything except mat73 comes preinstalled in Colab, and the notebook installs mat73 itself.

## Dataset citation

Yongsen Ma, Gang Zhou, Shuangquan Wang, Hongyang Zhao, and Woosub Jung. 2018. SignFi: Sign Language Recognition Using WiFi. *Proc. ACM IMWUT* 2, 1, Article 23. https://doi.org/10.1145/3191755
