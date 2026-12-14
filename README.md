# Expense Data Cleaning and Exploratory Data Analysis

## Project overview
This beginner-level project uses a fictional expense dataset to demonstrate data cleaning and exploratory analysis with Python.

## Tools
- Python
- NumPy
- Pandas
- Matplotlib

## Files
- `expenses.csv` — original fictional dataset (14 rows; includes missing Amount values and one duplicate row).
- `clean.py` — source code for cleaning, category totals, and chart generation.
- `clean.csv` — cleaned output generated from the original dataset.
- `expense_analysis.png` — labelled category-wise bar chart.
- `test_cases.py` — normal and boundary tests.

## How to run
1. Install Python 3.
2. Open a terminal in this folder.
3. Install dependencies:
   ```bash
   python -m pip install pandas numpy matplotlib
   ```
4. Run the project:
   ```bash
   python clean.py
   ```
5. The program reads `expenses.csv` and creates/updates `clean.csv` and `expense_analysis.png`.

## Cleaning steps
1. Check that required columns are present.
2. Remove exact duplicate rows.
3. Convert Amount values to numeric values.
4. Fill missing Amount values with the mean for the same category.
5. If a category has no known amount, use the overall median; if all amounts are missing, use 0.
6. Remove rows with missing Date or Category.

## Observations
- The original dataset contains 14 records.
- One exact duplicate record is removed.
- Missing expense amounts are filled using category-wise averages.
- Category totals and the bar chart make it easier to compare spending categories.

## Testing
Run:
```bash
python test_cases.py
```
The tests cover normal cleaning, duplicate removal, missing-value handling, an empty dataset, and a category with all Amount values missing.

## Limitations
- The dataset is fictional and small.
- Category-wise averages can change when the dataset changes.
- The analysis does not include budgets, currencies, or real bank transactions.
