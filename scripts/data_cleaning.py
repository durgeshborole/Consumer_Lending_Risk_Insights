"""
Credit Risk Project - Data Cleaning
This script prepares the applicant and previous-loan data for the EDA
and hypothesis-testing steps in the project.

Keep the three CSV files in the same folder as this script, then run:
    python data_cleaning.py

The original CSV files are not changed. Cleaned files and reports are saved
inside the "cleaned_data" folder.
"""

from pathlib import Path
import numpy as np
import pandas as pd


# Find the input files beside this script and create a folder for the results.
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "cleaned_data"
OUTPUT_DIR.mkdir(exist_ok=True)

APPLICANTS_FILE = BASE_DIR / "credit_risk_applicants.csv"
PREVIOUS_LOANS_FILE = BASE_DIR / "credit_risk_previous_loans.csv"
METADATA_FILE = BASE_DIR / "credit_risk_metadata.csv"


# Load all three files so the metadata is available when checking column meaning.
print("Loading the credit risk datasets...")
applicants = pd.read_csv(APPLICANTS_FILE)
prev_loans = pd.read_csv(PREVIOUS_LOANS_FILE)
metadata = pd.read_csv(METADATA_FILE, encoding="cp1252")

print(f"Applicants dataset: {applicants.shape}")
print(f"Previous loans dataset: {prev_loans.shape}")
print(f"Metadata dataset: {metadata.shape}")


# Work on copies so the original data stays untouched.
app_clean = applicants.copy()
prev_clean = prev_loans.copy()


# Check duplicate rows and applicant IDs before making any changes.
duplicate_report = pd.DataFrame({
    "Dataset": ["Applicants", "Previous loans"],
    "Duplicate rows": [
        app_clean.duplicated().sum(),
        prev_clean.duplicated().sum()
    ]
})

if "SK_ID_CURR" in app_clean.columns:
    duplicate_applicant_ids = app_clean["SK_ID_CURR"].duplicated().sum()
else:
    duplicate_applicant_ids = np.nan

duplicate_report["Duplicate applicant IDs"] = [
    duplicate_applicant_ids, np.nan
]
duplicate_report.to_csv(OUTPUT_DIR / "duplicate_report.csv", index=False)

print("\nDuplicate check:")
print(duplicate_report.to_string(index=False))


# Save the missing-value counts first, so we can see where data is incomplete.
missing_before = pd.DataFrame({
    "Applicants_missing": app_clean.isnull().sum(),
    "Previous_loans_missing": prev_clean.isnull().sum()
})
missing_before.to_csv(OUTPUT_DIR / "missing_values_before.csv")
print("\nMissing-value reports saved.")


# The value 365243 is a placeholder for unknown employment duration.
# Replace it with NaN before calculating employment years.
if "DAYS_EMPLOYED" in app_clean.columns:
    app_clean["DAYS_EMPLOYED"] = app_clean["DAYS_EMPLOYED"].replace(
        365243, np.nan
    )


# Keep missing-value flags for important external scores and car age.
# These flags can be useful later because missing information may itself
# carry a signal about the applicant.
columns_to_track = [
    "EXT_SOURCE_1",
    "EXT_SOURCE_2",
    "EXT_SOURCE_3",
    "OWN_CAR_AGE"
]

for column in columns_to_track:
    if column in app_clean.columns:
        app_clean[column + "_MISSING"] = (
            app_clean[column].isna().astype(int)
        )


# For categorical fields, use "Unknown" rather than dropping those records.
applicant_categorical_columns = [
    "NAME_TYPE_SUITE",
    "OCCUPATION_TYPE",
    "FONDKAPREMONT_MODE",
    "HOUSETYPE_MODE",
    "WALLSMATERIAL_MODE",
    "CODE_GENDER",
    "NAME_EDUCATION_TYPE",
    "NAME_HOUSING_TYPE",
    "FLAG_OWN_CAR",
    "FLAG_OWN_REALTY"
]

for column in applicant_categorical_columns:
    if column in app_clean.columns:
        app_clean[column] = app_clean[column].fillna("Unknown")

previous_categorical_columns = [
    "NAME_TYPE_SUITE",
    "PRODUCT_COMBINATION"
]

for column in previous_categorical_columns:
    if column in prev_clean.columns:
        prev_clean[column] = prev_clean[column].fillna("Unknown")

# One gender code in this dataset is not a usable category, so label it clearly.
if "CODE_GENDER" in app_clean.columns:
    app_clean["CODE_GENDER"] = app_clean["CODE_GENDER"].replace(
        "XNA", "Unknown"
    )


# Check numeric columns for unusual negative values.
# The script reports these values instead of deleting rows automatically.
applicant_amount_columns = [
    "AMT_INCOME_TOTAL",
    "AMT_CREDIT",
    "AMT_ANNUITY",
    "AMT_GOODS_PRICE"
]

previous_amount_columns = [
    "AMT_CREDIT",
    "AMT_APPLICATION",
    "AMT_DOWN_PAYMENT",
    "AMT_ANNUITY"
]

anomaly_rows = []

for column in applicant_amount_columns:
    if column in app_clean.columns:
        anomaly_rows.append({
            "Dataset": "Applicants",
            "Column": column,
            "Negative values": int((app_clean[column] < 0).sum()),
            "Zero values": int((app_clean[column] == 0).sum())
        })

for column in previous_amount_columns:
    if column in prev_clean.columns:
        anomaly_rows.append({
            "Dataset": "Previous loans",
            "Column": column,
            "Negative values": int((prev_clean[column] < 0).sum()),
            "Zero values": int((prev_clean[column] == 0).sum())
        })

anomaly_report = pd.DataFrame(anomaly_rows)
anomaly_report.to_csv(OUTPUT_DIR / "numeric_anomaly_report.csv", index=False)

print("\nNumeric anomaly check:")
print(anomaly_report.to_string(index=False))


# Create age and employment features in years to make the values easier to read.
if "DAYS_BIRTH" in app_clean.columns:
    app_clean["AGE"] = app_clean["DAYS_BIRTH"].abs() / 365

if "DAYS_EMPLOYED" in app_clean.columns:
    app_clean["EMPLOYMENT_YEARS"] = (
        app_clean["DAYS_EMPLOYED"].abs() / 365
    )


# Use the IQR method to flag outliers in important numeric applicant columns.
# Outliers are kept in the dataset for now; they should only be removed or
# capped if there is a clear business or data-quality reason.
def detect_outliers(dataframe, columns):
    results = []

    for column in columns:
        if column not in dataframe.columns:
            continue

        values = pd.to_numeric(dataframe[column], errors="coerce").dropna()

        if values.empty:
            results.append({
                "Column": column,
                "Lower limit": np.nan,
                "Upper limit": np.nan,
                "Outlier count": 0,
                "Outlier percentage": 0.0
            })
            continue

        q1 = values.quantile(0.25)
        q3 = values.quantile(0.75)
        iqr = q3 - q1
        lower_limit = q1 - 1.5 * iqr
        upper_limit = q3 + 1.5 * iqr

        outlier_count = int(
            ((values < lower_limit) | (values > upper_limit)).sum()
        )

        results.append({
            "Column": column,
            "Lower limit": lower_limit,
            "Upper limit": upper_limit,
            "Outlier count": outlier_count,
            "Outlier percentage": (
                outlier_count / len(values) * 100 if len(values) else 0
            )
        })

    return pd.DataFrame(results)


outlier_columns = [
    "AMT_INCOME_TOTAL",
    "AMT_CREDIT",
    "AMT_ANNUITY",
    "AMT_GOODS_PRICE",
    "CNT_CHILDREN",
    "CNT_FAM_MEMBERS",
    "OWN_CAR_AGE"
]

outlier_report = detect_outliers(app_clean, outlier_columns)
outlier_report.to_csv(OUTPUT_DIR / "outlier_report.csv", index=False)

print("\nOutlier report:")
print(outlier_report.to_string(index=False))


# Save the missing-value counts after the selected cleaning steps.
missing_after = pd.DataFrame({
    "Applicants_missing": app_clean.isnull().sum(),
    "Previous_loans_missing": prev_clean.isnull().sum()
})
missing_after.to_csv(OUTPUT_DIR / "missing_values_after.csv")


# Save the cleaned datasets for use in the analysis notebook.
app_clean.to_csv(OUTPUT_DIR / "credit_risk_applicants_cleaned.csv", index=False)
prev_clean.to_csv(OUTPUT_DIR / "credit_risk_previous_loans_cleaned.csv", index=False)

print("\nData cleaning completed.")
print(f"Cleaned applicants dataset: {app_clean.shape}")
print(f"Cleaned previous loans dataset: {prev_clean.shape}")
print(f"All cleaned files and reports are saved in: {OUTPUT_DIR}")
