import pandas as pd


REQUIRED_COLUMNS = [
    "gender",
    "ssc_p",
    "ssc_b",
    "hsc_p",
    "hsc_b",
    "hsc_s",
    "degree_p",
    "degree_t",
    "workex",
    "etest_p",
    "specialisation",
    "mba_p",
    "status",
    "salary",
    "College",
    "Batch",
    "Company",
    "Application_Date",
    "Offer_Date",
]


# ----------------------------------------------------
# Required Columns
# ----------------------------------------------------

def check_required_columns(df):

    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    return missing


# ----------------------------------------------------
# Missing Values
# ----------------------------------------------------

def missing_values(df):

    missing = (
        df.isnull()
        .sum()
        .reset_index()
    )

    missing.columns = [
        "Column",
        "Missing Values",
    ]

    missing = missing[
        missing["Missing Values"] > 0
    ]

    return missing


# ----------------------------------------------------
# Duplicate Rows
# ----------------------------------------------------

def duplicate_rows(df):

    return int(df.duplicated().sum())


# ----------------------------------------------------
# Empty Dataset
# ----------------------------------------------------

def empty_dataset(df):

    return len(df) == 0


# ----------------------------------------------------
# Percentage Validation
# ----------------------------------------------------

def invalid_percentages(df):

    columns = [
        "ssc_p",
        "hsc_p",
        "degree_p",
        "etest_p",
        "mba_p",
    ]

    report = []

    for column in columns:

        invalid = df[
            (df[column] < 0) |
            (df[column] > 100)
        ]

        report.append({
            "Column": column,
            "Invalid Records": len(invalid),
        })

    return pd.DataFrame(report)


# ----------------------------------------------------
# Salary Validation
# ----------------------------------------------------

def salary_validation(df):

    placed = df[
        df["status"] == "Placed"
    ]

    unplaced = df[
        df["status"] != "Placed"
    ]

    placed_missing = placed[
        placed["salary"].isna()
    ]

    negative_salary = placed[
        placed["salary"] < 0
    ]

    unplaced_salary = unplaced[
        unplaced["salary"].notna()
    ]

    return {
        "Placed Missing Salary": len(placed_missing),
        "Negative Salary": len(negative_salary),
        "Unplaced With Salary": len(unplaced_salary),
    }


# ----------------------------------------------------
# Invalid Status
# ----------------------------------------------------

def status_validation(df):

    valid = [
        "Placed",
        "Not Placed",
    ]

    invalid = df[
        ~df["status"].isin(valid)
    ]

    return len(invalid)


# ----------------------------------------------------
# Date Validation
# ----------------------------------------------------

def date_validation(df):

    invalid = df[
        (df["Offer_Date"].notna()) &
        (
            df["Offer_Date"] <
            df["Application_Date"]
        )
    ]

    return len(invalid)


# ----------------------------------------------------
# Company Validation
# ----------------------------------------------------

def company_validation(df):

    invalid = df[
        (df["status"] == "Placed") &
        (df["Company"] == "Not Placed")
    ]

    return len(invalid)


# ----------------------------------------------------
# Batch Validation
# ----------------------------------------------------

def batch_validation(df):

    invalid = df[
        (df["Batch"] < 2020) |
        (df["Batch"] > 2030)
    ]

    return len(invalid)


# ----------------------------------------------------
# Overall Validation Summary
# ----------------------------------------------------

def validation_summary(df):

    summary = {

        "Dataset Empty":
            empty_dataset(df),

        "Duplicate Rows":
            duplicate_rows(df),

        "Missing Columns":
            len(check_required_columns(df)),

        "Missing Values":
            int(df.isnull().sum().sum()),

        "Invalid Status":
            status_validation(df),

        "Invalid Dates":
            date_validation(df),

        "Invalid Company":
            company_validation(df),

        "Invalid Batch":
            batch_validation(df),

    }

    salary = salary_validation(df)

    summary.update(salary)

    return summary


# ----------------------------------------------------
# Quality Score
# ----------------------------------------------------

def quality_score(df):

    score = 100

    score -= duplicate_rows(df)

    score -= int(df.isnull().sum().sum() * 0.10)

    score -= status_validation(df)

    score -= date_validation(df)

    score -= company_validation(df)

    score -= batch_validation(df)

    score = max(0, score)

    return score


# ----------------------------------------------------
# Validation Result
# ----------------------------------------------------

def validate_dataset(df):

    result = {

        "Required Columns":
            check_required_columns(df),

        "Missing Values":
            missing_values(df),

        "Duplicates":
            duplicate_rows(df),

        "Invalid Percentages":
            invalid_percentages(df),

        "Salary Validation":
            salary_validation(df),

        "Quality Score":
            quality_score(df),

        "Summary":
            validation_summary(df)

    }

    return result