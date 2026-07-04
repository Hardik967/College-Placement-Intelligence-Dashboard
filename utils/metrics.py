import pandas as pd
import numpy as np


# ----------------------------------------------------
# Basic Metrics
# ----------------------------------------------------

def total_students(df):
    return len(df)


def placed_students(df):
    return len(df[df["status"] == "Placed"])


def unplaced_students(df):
    return len(df[df["status"] != "Placed"])


def placement_rate(df):
    total = total_students(df)

    if total == 0:
        return 0

    return round((placed_students(df) / total) * 100, 2)


# ----------------------------------------------------
# Salary Metrics
# ----------------------------------------------------

def salary_dataframe(df):
    salary_df = df[df["status"] == "Placed"].copy()

    salary_df = salary_df.dropna(subset=["salary"])

    salary_df = salary_df[salary_df["salary"] > 0]

    return salary_df


def average_salary(df):
    salary_df = salary_dataframe(df)

    if salary_df.empty:
        return 0

    return round(salary_df["salary"].mean(), 2)


def median_salary(df):
    salary_df = salary_dataframe(df)

    if salary_df.empty:
        return 0

    return round(salary_df["salary"].median(), 2)


def highest_salary(df):
    salary_df = salary_dataframe(df)

    if salary_df.empty:
        return 0

    return int(salary_df["salary"].max())


def lowest_salary(df):
    salary_df = salary_dataframe(df)

    if salary_df.empty:
        return 0

    return int(salary_df["salary"].min())


# ----------------------------------------------------
# Academic Metrics
# ----------------------------------------------------

def average_ssc(df):
    return round(df["ssc_p"].mean(), 2)


def average_hsc(df):
    return round(df["hsc_p"].mean(), 2)


def average_degree(df):
    return round(df["degree_p"].mean(), 2)


def average_mba(df):
    return round(df["mba_p"].mean(), 2)


def average_employability(df):
    return round(df["etest_p"].mean(), 2)


# ----------------------------------------------------
# Gender Metrics
# ----------------------------------------------------

def gender_summary(df):

    summary = (
        df.groupby("gender")
        .agg(
            Students=("gender", "count"),
            Placed=("status", lambda x: (x == "Placed").sum())
        )
        .reset_index()
    )

    summary["Placement Rate"] = (
        summary["Placed"] /
        summary["Students"] * 100
    ).round(2)

    return summary


# ----------------------------------------------------
# Degree Metrics
# ----------------------------------------------------

def degree_summary(df):

    summary = (
        df.groupby("degree_t")
        .agg(
            Students=("degree_t", "count"),
            Placed=("status", lambda x: (x == "Placed").sum())
        )
        .reset_index()
    )

    summary["Placement Rate"] = (
        summary["Placed"] /
        summary["Students"] * 100
    ).round(2)

    return summary


# ----------------------------------------------------
# Work Experience Metrics
# ----------------------------------------------------

def workex_summary(df):

    summary = (
        df.groupby("workex")
        .agg(
            Students=("workex", "count"),
            Placed=("status", lambda x: (x == "Placed").sum())
        )
        .reset_index()
    )

    summary["Placement Rate"] = (
        summary["Placed"] /
        summary["Students"] * 100
    ).round(2)

    return summary


# ----------------------------------------------------
# Specialisation Metrics
# ----------------------------------------------------

def specialization_summary(df):

    summary = (
        df.groupby("specialisation")
        .agg(
            Students=("specialisation", "count"),
            Placed=("status", lambda x: (x == "Placed").sum())
        )
        .reset_index()
    )

    summary["Placement Rate"] = (
        summary["Placed"] /
        summary["Students"] * 100
    ).round(2)

    return summary


# ----------------------------------------------------
# Company Metrics
# ----------------------------------------------------

def company_summary(df):

    placed = df[df["status"] == "Placed"]

    if placed.empty:
        return pd.DataFrame()

    summary = (
        placed.groupby("Company")
        .agg(
            Offers=("Company", "count"),
            Average_Salary=("salary", "mean"),
            Highest_Salary=("salary", "max")
        )
        .reset_index()
    )

    summary["Average_Salary"] = (
        summary["Average_Salary"]
        .round(0)
        .astype(int)
    )

    return summary.sort_values(
        by="Offers",
        ascending=False
    )


# ----------------------------------------------------
# College Metrics
# ----------------------------------------------------

def college_summary(df):

    summary = (
        df.groupby("College")
        .agg(
            Students=("College", "count"),
            Placed=("status", lambda x: (x == "Placed").sum())
        )
        .reset_index()
    )

    summary["Placement Rate"] = (
        summary["Placed"] /
        summary["Students"] * 100
    ).round(2)

    return summary


# ----------------------------------------------------
# Batch Metrics
# ----------------------------------------------------

def batch_summary(df):

    summary = (
        df.groupby("Batch")
        .agg(
            Students=("Batch", "count"),
            Placed=("status", lambda x: (x == "Placed").sum())
        )
        .reset_index()
    )

    summary["Placement Rate"] = (
        summary["Placed"] /
        summary["Students"] * 100
    ).round(2)

    return summary.sort_values("Batch")


# ----------------------------------------------------
# Monthly Offers
# ----------------------------------------------------

def monthly_offers(df):

    placed = df[df["status"] == "Placed"].copy()

    if placed.empty:
        return pd.DataFrame()

    placed["Month"] = (
        placed["Offer_Date"]
        .dt.to_period("M")
        .astype(str)
    )

    summary = (
        placed.groupby("Month")
        .size()
        .reset_index(name="Offers")
    )

    return summary


# ----------------------------------------------------
# Top Salary Students
# ----------------------------------------------------

def top_salary_students(df, n=10):

    placed = salary_dataframe(df)

    if placed.empty:
        return pd.DataFrame()

    columns = [
        "gender",
        "degree_t",
        "specialisation",
        "salary",
        "Company",
        "College",
    ]

    return (
        placed[columns]
        .sort_values(
            by="salary",
            ascending=False
        )
        .head(n)
    )


# ----------------------------------------------------
# KPI Dictionary
# ----------------------------------------------------

def get_dashboard_metrics(df):

    return {

        "Total Students": total_students(df),

        "Placed Students": placed_students(df),

        "Unplaced Students": unplaced_students(df),

        "Placement Rate": placement_rate(df),

        "Average Salary": average_salary(df),

        "Median Salary": median_salary(df),

        "Highest Salary": highest_salary(df),

        "Lowest Salary": lowest_salary(df),

        "Average SSC": average_ssc(df),

        "Average HSC": average_hsc(df),

        "Average Degree": average_degree(df),

        "Average MBA": average_mba(df),

        "Average Employability": average_employability(df)

    }