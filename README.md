# Consumer Lending Risk Analytics

## Project Overview

This project focuses on analyzing consumer lending data to identify factors that influence loan defaults and assess credit risk. The goal is to help financial institutions make better lending decisions, reduce the risk of loan defaults, and improve their credit approval strategies through data-driven insights.

The analysis uses applicant information and previous loan application records to understand customer financial behavior and identify patterns associated with payment difficulties.

## Project Objectives

- Understand applicant demographics and financial characteristics.
- Identify factors associated with loan defaults.
- Compare defaulters and non-defaulters.
- Analyze previous loan application history.
- Perform statistical hypothesis testing.
- Identify patterns and relationships between important variables.
- Provide actionable recommendations for better credit risk management.

## Dataset Description

The project uses three datasets:

| Dataset | Description |
|---|---|
| `credit_risk_applicants.csv` | Contains applicant information, financial details, employment, demographics, and loan repayment status. |
| `credit_risk_previous_loans.csv` | Contains information about applicants' previous loan applications and their statuses. |
| `credit_risk_metadata.csv` | Contains descriptions and explanations of dataset variables. |

**Target Variable:**

- `TARGET = 1`: Applicant experienced payment difficulties.
- `TARGET = 0`: Applicant repaid the loan on time.

*Note: Raw datasets are not included in this GitHub repository because of their large file sizes.*

## Project Structure

```text
Eda2/
│
├── data/                   # Data storage
│
├── raw/                    # Original datasets (not uploaded)
│
├── notebooks/              # Jupyter notebooks for analysis
│
├── reports/                # Project reports
│
├── scripts/                # Python scripts
│   └── data_cleaning.py
│
├── visualizations/         # Generated charts and graphs
│
├── .gitignore              # Excludes large datasets and unnecessary files
│
└── README.md               # Project documentation
```

## Technologies and Tools

- **Python** – Data analysis and processing
- **Pandas** – Data manipulation
- **NumPy** – Numerical operations
- **Matplotlib** – Data visualization
- **Seaborn** – Statistical visualization
- **SciPy** – Statistical hypothesis testing
- **Statsmodels** – Statistical analysis
- **Jupyter Notebook** – Interactive analysis

## Project Workflow

### 1. Data Cleaning
- Check missing values and duplicate records.
- Identify invalid and inconsistent values.
- Handle special values such as `DAYS_EMPLOYED = 365243`.
- Identify outliers and unusual observations.
- Prepare datasets for further analysis.

### 2. Exploratory Data Analysis (EDA)
- Analyze applicant demographics.
- Study income, credit amount, annuity, and employment.
- Compare default rates across different applicant groups.
- Explore relationships between financial variables and loan defaults.
- Perform correlation analysis.

### 3. Statistical Analysis
Perform hypothesis tests to investigate relationships and differences, including:

- Independent and Welch's t-tests.
- Chi-square tests.
- Z-tests for proportions.
- ANOVA.
- Variance tests.

### 4. Data Visualization
Create charts and graphs to identify trends, patterns, and relationships in the data.

### 5. Business Recommendations
Use the findings to suggest improvements in credit approval strategies, risk assessment, and lending policies.

## How to Run the Project

### Prerequisites

Install Python and the required libraries:

```bash
pip install pandas numpy matplotlib seaborn scipy statsmodels jupyter
```

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Navigate to the Project Folder

```bash
cd Eda2
```

### Step 3: Add the Datasets

Download the original datasets and place them in the appropriate local data folder.

The raw datasets are excluded from GitHub because of their large file sizes.

### Step 4: Run the Data Cleaning Script

```bash
python scripts/data_cleaning.py
```

Make sure the script's input file paths match your local dataset locations.

### Step 5: Open Jupyter Notebook

```bash
jupyter notebook
```

Open the notebook inside the `notebooks/` directory and execute the cells.

## Expected Outcomes

- Identification of important factors associated with loan defaults.
- Understanding of differences between defaulters and non-defaulters.
- Insights into applicant financial and repayment behavior.
- Statistical evidence supporting the analysis.
- Data-driven recommendations for credit risk management.

## Disclaimer

This project is intended for educational and analytical purposes. Statistical relationships identified in the analysis do not necessarily imply causation. Lending decisions should also consider fairness, regulatory requirements, and appropriate model validation.

---

**Project:** Consumer Lending Risk Analytics  
**Domain:** Banking and Financial Analytics  
**Focus:** Exploratory Data Analysis, Statistical Hypothesis Testing, and Credit Risk Insights
