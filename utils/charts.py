import pandas as pd
import plotly.express as px


# -----------------------------------------------------
# Placement Status
# -----------------------------------------------------

def placement_status_chart(df):

    status = (
        df["status"]
        .value_counts()
        .reset_index()
    )

    status.columns = ["Status", "Students"]

    fig = px.pie(
        status,
        names="Status",
        values="Students",
        title="Placement Status Distribution",
        hole=0.45,
    )

    fig.update_layout(height=450)

    return fig


# -----------------------------------------------------
# Gender-wise Placement
# -----------------------------------------------------

def gender_chart(df):

    summary = (
        df.groupby(["gender", "status"])
        .size()
        .reset_index(name="Students")
    )

    fig = px.bar(
        summary,
        x="gender",
        y="Students",
        color="status",
        barmode="group",
        title="Gender-wise Placement",
    )

    fig.update_layout(height=450)

    return fig


# -----------------------------------------------------
# Degree-wise Placement
# -----------------------------------------------------

def degree_chart(df):

    summary = (
        df.groupby(["degree_t", "status"])
        .size()
        .reset_index(name="Students")
    )

    fig = px.bar(
        summary,
        x="degree_t",
        y="Students",
        color="status",
        title="Placement by Degree",
    )

    fig.update_layout(height=450)

    return fig


# -----------------------------------------------------
# Work Experience
# -----------------------------------------------------

def workex_chart(df):

    summary = (
        df.groupby(["workex", "status"])
        .size()
        .reset_index(name="Students")
    )

    fig = px.bar(
        summary,
        x="workex",
        y="Students",
        color="status",
        title="Placement by Work Experience",
    )

    fig.update_layout(height=450)

    return fig


# -----------------------------------------------------
# Specialisation
# -----------------------------------------------------

def specialization_chart(df):

    summary = (
        df.groupby(["specialisation", "status"])
        .size()
        .reset_index(name="Students")
    )

    fig = px.bar(
        summary,
        x="specialisation",
        y="Students",
        color="status",
        title="Placement by MBA Specialisation",
    )

    fig.update_layout(height=450)

    return fig


# -----------------------------------------------------
# Company Hiring
# -----------------------------------------------------

def company_chart(df):

    placed = df[df["status"] == "Placed"]

    if placed.empty:
        return None

    summary = (
        placed.groupby("Company")
        .size()
        .reset_index(name="Offers")
    )

    fig = px.bar(
        summary.sort_values("Offers", ascending=False),
        x="Company",
        y="Offers",
        title="Company-wise Offers",
    )

    fig.update_layout(height=450)

    return fig


# -----------------------------------------------------
# College Placement
# -----------------------------------------------------

def college_chart(df):

    summary = (
        df.groupby("College")
        .size()
        .reset_index(name="Students")
    )

    fig = px.bar(
        summary,
        x="College",
        y="Students",
        title="Students by College",
    )

    fig.update_layout(height=450)

    return fig


# -----------------------------------------------------
# Batch Analysis
# -----------------------------------------------------

def batch_chart(df):

    summary = (
        df.groupby("Batch")
        .size()
        .reset_index(name="Students")
    )

    fig = px.bar(
        summary,
        x="Batch",
        y="Students",
        title="Students by Batch",
    )

    fig.update_layout(height=450)

    return fig


# -----------------------------------------------------
# Salary Distribution
# -----------------------------------------------------

def salary_distribution(df):

    placed = df[
        (df["status"] == "Placed") &
        (df["salary"].notna())
    ]

    if placed.empty:
        return None

    fig = px.histogram(
        placed,
        x="salary",
        nbins=20,
        title="Salary Distribution",
    )

    fig.update_layout(height=450)

    return fig


# -----------------------------------------------------
# Salary by Degree
# -----------------------------------------------------

def salary_degree_chart(df):

    placed = df[
        (df["status"] == "Placed") &
        (df["salary"].notna())
    ]

    if placed.empty:
        return None

    fig = px.box(
        placed,
        x="degree_t",
        y="salary",
        title="Salary by Degree",
    )

    fig.update_layout(height=450)

    return fig


# -----------------------------------------------------
# Salary by Gender
# -----------------------------------------------------

def salary_gender_chart(df):

    placed = df[
        (df["status"] == "Placed") &
        (df["salary"].notna())
    ]

    if placed.empty:
        return None

    fig = px.box(
        placed,
        x="gender",
        y="salary",
        title="Salary by Gender",
    )

    fig.update_layout(height=450)

    return fig


# -----------------------------------------------------
# Employability Distribution
# -----------------------------------------------------

def employability_chart(df):

    fig = px.histogram(
        df,
        x="etest_p",
        nbins=20,
        title="Employability Test Score Distribution",
    )

    fig.update_layout(height=450)

    return fig


# -----------------------------------------------------
# Employability vs Salary
# -----------------------------------------------------

def employability_salary_chart(df):

    placed = df[
        (df["status"] == "Placed") &
        (df["salary"].notna())
    ]

    if placed.empty:
        return None

    fig = px.scatter(
        placed,
        x="etest_p",
        y="salary",
        color="gender",
        hover_data=["Company"],
        title="Employability Score vs Salary",
    )

    fig.update_layout(height=450)

    return fig


# -----------------------------------------------------
# Academic Percentage Distribution
# -----------------------------------------------------

def academic_distribution(df):

    long_df = pd.DataFrame({
        "Percentage": pd.concat([
            df["ssc_p"],
            df["hsc_p"],
            df["degree_p"],
            df["mba_p"]
        ]),
        "Exam": (
            ["SSC"] * len(df) +
            ["HSC"] * len(df) +
            ["Degree"] * len(df) +
            ["MBA"] * len(df)
        )
    })

    fig = px.box(
        long_df,
        x="Exam",
        y="Percentage",
        title="Academic Percentage Distribution",
    )

    fig.update_layout(height=450)

    return fig


# -----------------------------------------------------
# Monthly Offers
# -----------------------------------------------------

def monthly_offers_chart(df):

    placed = df[df["status"] == "Placed"].copy()

    if placed.empty:
        return None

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

    fig = px.line(
        summary,
        x="Month",
        y="Offers",
        markers=True,
        title="Monthly Offers Trend",
    )

    fig.update_layout(height=450)

    return fig


# -----------------------------------------------------
# Correlation Heatmap
# -----------------------------------------------------

def correlation_heatmap(df):

    corr = df[
        [
            "ssc_p",
            "hsc_p",
            "degree_p",
            "etest_p",
            "mba_p",
            "salary"
        ]
    ].corr(numeric_only=True)

    fig = px.imshow(
        corr,
        text_auto=True,
        aspect="auto",
        title="Correlation Heatmap",
    )

    fig.update_layout(height=500)

    return fig


# -----------------------------------------------------
# Top Salary Table
# -----------------------------------------------------

def top_salary_table(df):

    placed = df[
        (df["status"] == "Placed") &
        (df["salary"].notna())
    ]

    if placed.empty:
        return pd.DataFrame()

    columns = [
        "gender",
        "degree_t",
        "specialisation",
        "salary",
        "Company",
        "College"
    ]

    return (
        placed[columns]
        .sort_values("salary", ascending=False)
        .head(10)
    )