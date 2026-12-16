# Project Nine — Government Budget Analysis

I built a Python generator to create 9,000 synthetic government project
records. I used Pandas, Matplotlib, and Seaborn to explore budget allocation,
spending, completion rates, and delays across 12 departments.

## Key findings

- Railways had the largest total budget allocation.
- Information Technology had the highest budget utilization (55.54%)
  and completion rate (28.76%).
- Environment had the highest share of projects marked Delayed (28.86%).
  Health had the lowest (22.27%), a gap of 6.59 percentage points.

## Run the project

Keep `government_budget_dataset.csv` in the same folder as both notebooks.
Use Python 3.14 with `pandas`, `numpy`, `matplotlib`, `seaborn`, and `ipykernel`
installed. Open the notebooks in VS Code, select your Python environment,
and run all cells.

- `01_Budget_Analytics.ipynb` contains the analysis and department summary.
- `visualisation.ipynb` contains the charts and their takeaways.
- `generate_budget_dataset.py` shows how I created the dataset.
  Use the bundled CSV to reproduce the findings above.

## Data limitations

The dataset is synthetic. The generator assigns spending ranges by project
status, so those rules influence the utilization patterns. Completed projects
have matching actual and expected completion dates, which limits the schedule
analysis to project status and planned timelines.