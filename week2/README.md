# Week 2 — Housing Data Analysis

This folder contains a Jupyter notebook that applies the Week 2 statistics, linear algebra, and machine-learning material to `Housing.csv`.

## Assignment overview

The exercise asks for a reproducible analysis workflow: inspect data quality and variable types; take and discuss a simple random sample; summarize and visualize house prices; compare prices by air-conditioning status; examine area–price covariance and correlation; distinguish association from causation; build a baseline and a linear regression model; evaluate predictions; and calculate L1 and L2 norms for a small residual vector. The extension adds a Welch two-sample t-test and Ridge/Lasso comparison.

The lecture slides provide the conceptual material. `DataAnalytics_class_Practice_Week2.py` is the instructor’s pandas and plotting example using classroom data; it is a programming reference, not the Housing assignment solution. The notebook applies those techniques to the Housing dataset.

## Files

- `Housing_Data_Analysis.ipynb` — step-by-step analysis, code, explanations, and two labelled plots.
- `Housing.csv` — input dataset.
- `Housing_Data_Analysis_作业说明与学习反思.md` — Chinese assignment explanation and learning reflection.
- `outputs/` — output folder associated with the project.

## Run the notebook

Open `Housing_Data_Analysis.ipynb` in Jupyter or VS Code and run the cells from top to bottom. The CSV is read using a path relative to this folder. The notebook uses a fixed random seed (`42`) for sampling and the 80/20 train/test split so that the workflow is reproducible.

Python packages used:

- pandas
- NumPy
- Matplotlib
- SciPy
- scikit-learn

## Analysis workflow

1. Inspect dimensions, data types, missing values, and duplicate rows.
2. Classify variables and draw a reproducible random sample of 50 rows.
3. Calculate price summary statistics and compare mean with median.
4. Plot the price distribution and area versus price, with points colored by air-conditioning status.
5. Compare air-conditioning groups and explain why group sizes affect the overall weighted mean.
6. Calculate sample covariance and Pearson correlation for area and price.
7. Split the data into training and test sets; compare a training-median baseline with linear regression using area, bedrooms, and bathrooms.
8. Report test MAE/MSE and inspect two predictions and their residual-vector norms.
9. As an extension, run Welch’s t-test and compare Ridge/Lasso models selected by five-fold cross-validation on training data only.

## Key results

| Analysis | Result |
|---|---:|
| Dataset | 545 rows × 13 columns |
| Missing / duplicate rows | 0 / 0 |
| Price mean / median | 4,766,729.25 / 4,340,000 |
| Price range | 1,750,000–13,300,000 |
| Area–price Pearson correlation | 0.536 |
| Air conditioning: mean price, no / yes | 4,191,939.68 / 6,013,220.58 |
| Test MAE, median baseline | 1,763,903.67 |
| Test MAE, linear regression | 1,265,275.67 |
| Test MSE, linear regression | 2,750,040,479,309.05 |
| Test MAE, Ridge / Lasso | 1,269,088.86 / 1,274,398.93 |

The CSV does not identify a currency or price unit. Values are therefore reported as recorded, without assigning a currency. The group difference and correlation are observational associations; they do not establish that air conditioning or floor area causes a particular price change. A single random test split also does not establish performance on a different market or time period.

## Reflection and limitations

The dataset has no documented source, location, collection date, or sampling method, so its target population is unknown. The model uses only three predictors and a single holdout split. Additional work should verify provenance and units, assess representativeness, examine residuals and possible nonlinear patterns, justify any added predictors, and validate with repeated cross-validation or independent data before practical use. In this run, regularized models did not improve test MAE over ordinary linear regression; this result is specific to the selected features and split.
