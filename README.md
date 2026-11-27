# Rule-Based AI: Car Evaluation

## Project contents
- `algorithm_1.py`: fixed expert IF-THEN rules.
- `algorithm_2.py`: weighted IF-THEN scoring rules.
- `run_experiment.py`: evaluates both systems on the same test partition.
- `requirements.txt`: required Python packages.

## Dataset
The programme downloads the Car Evaluation dataset from the UCI archive
on its first run. The dataset contains 1,728 records, six categorical input
attributes and a four-class target. The source is the UCI Machine Learning
Repository: https://archive.ics.uci.edu/dataset/19/car+evaluation

## Run on Windows
1. Install Python 3.
2. Open PowerShell in this project folder.
3. Create a virtual environment (optional):
   `py -m venv venv`
4. Activate it:
   `.\venv\Scripts\Activate.ps1`
5. Install packages:
   `py -m pip install -r requirements.txt`
6. Run:
   `py run_experiment.py`

The first run requires an internet connection to download `car.data`.
The programme creates `experiment_results.csv` and `test_predictions.csv`.

## Evaluation design
A stratified 70:30 split with random_state=42 is used. Both algorithms
receive the same test records. The training partition is not used to fit
either algorithm: both systems use hand-authored rules. Accuracy and
macro-averaged precision, recall and F1-score are reported, together with
per-class reports and confusion matrices.

## AI-use declaration
ChatGPT was used to assist with initial code drafting and organisation.
The student must run and verify the programme, understand each rule,
critically evaluate the outputs, and disclose this assistance in accordance
with the assessment brief. Do not submit results until the code has been run.
