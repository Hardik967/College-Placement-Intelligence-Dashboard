import streamlit as st
import pandas as pd

from utils.data_loader import load_data
from utils.metrics import (
    get_dashboard_metrics,
    gender_summary,
    degree_summary,
    workex_summary,
    specialization_summary,
    company_summary,
    college_summary,
    batch_summary,
    top_salary_students,
)

from utils.validation import validate_dataset

from utils.charts import (
    placement_status_chart,
    gender_chart,
    degree_chart,
    workex_chart,
    specialization_chart,
    company_chart,
    college_chart,
    batch_chart,
    salary_distribution,
    salary_degree_chart,
    salary_gender_chart,
    employability_chart,
    employability_salary_chart,
    academic_distribution,
    monthly_offers_chart,
    correlation_heatmap,
    top_salary_table,
)


st.set_page_config(
    page_title="College Placement Intelligence Dashboard",
    page_icon="🎓",
    layout="wide",
)

st.title("🎓 College Placement Intelligence Dashboard")
st.markdown("### Placement Analytics & Reporting Portal")

st.divider()

# -----------------------------------------------------
# Load Dataset
# -----------------------------------------------------

try:
    df = load_data("data/Placement_Data_Full_Class.csv")

except Exception as e:
    st.error(str(e))
    st.stop()


# -----------------------------------------------------
# Sidebar
# -----------------------------------------------------

st.sidebar.header("Dashboard Filters")

college = st.sidebar.multiselect(
    "College",
    sorted(df["College"].unique()),
    default=sorted(df["College"].unique()),
)

batch = st.sidebar.multiselect(
    "Batch",
    sorted(df["Batch"].unique()),
    default=sorted(df["Batch"].unique()),
)

gender = st.sidebar.multiselect(
    "Gender",
    sorted(df["gender"].unique()),
    default=sorted(df["gender"].unique()),
)

degree = st.sidebar.multiselect(
    "Degree",
    sorted(df["degree_t"].unique()),
    default=sorted(df["degree_t"].unique()),
)

specialisation = st.sidebar.multiselect(
    "MBA Specialisation",
    sorted(df["specialisation"].unique()),
    default=sorted(df["specialisation"].unique()),
)

status = st.sidebar.multiselect(
    "Placement Status",
    sorted(df["status"].unique()),
    default=sorted(df["status"].unique()),
)

workex = st.sidebar.multiselect(
    "Work Experience",
    sorted(df["workex"].unique()),
    default=sorted(df["workex"].unique()),
)

company = st.sidebar.multiselect(
    "Company",
    sorted(df["Company"].unique()),
    default=sorted(df["Company"].unique()),
)

# -----------------------------------------------------
# Apply Filters
# -----------------------------------------------------

filtered_df = df[
    (df["College"].isin(college))
    &
    (df["Batch"].isin(batch))
    &
    (df["gender"].isin(gender))
    &
    (df["degree_t"].isin(degree))
    &
    (df["specialisation"].isin(specialisation))
    &
    (df["status"].isin(status))
    &
    (df["workex"].isin(workex))
    &
    (df["Company"].isin(company))
]

if filtered_df.empty:
    st.warning("No records found for selected filters.")
    st.stop()

# -----------------------------------------------------
# KPI Section
# -----------------------------------------------------

metrics = get_dashboard_metrics(filtered_df)

st.subheader("Dashboard Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Students",
    metrics["Total Students"],
)

c2.metric(
    "Placed Students",
    metrics["Placed Students"],
)

c3.metric(
    "Placement Rate",
    f'{metrics["Placement Rate"]}%',
)

c4.metric(
    "Average Salary",
    f'₹ {metrics["Average Salary"]:,.0f}',
)

c5, c6, c7, c8 = st.columns(4)

c5.metric(
    "Highest Salary",
    f'₹ {metrics["Highest Salary"]:,.0f}',
)

c6.metric(
    "Median Salary",
    f'₹ {metrics["Median Salary"]:,.0f}',
)

c7.metric(
    "Average MBA %",
    metrics["Average MBA"],
)

c8.metric(
    "Employability Score",
    metrics["Average Employability"],
)

st.divider()

# -----------------------------------------------------
# Placement Overview
# -----------------------------------------------------

st.header("Placement Overview")

left, right = st.columns(2)

with left:
    st.plotly_chart(
        placement_status_chart(filtered_df),
        use_container_width=True,
    )

with right:
    chart = company_chart(filtered_df)

    if chart:
        st.plotly_chart(
            chart,
            use_container_width=True,
        )
    else:
        st.info("No placement data available.")

# -----------------------------------------------------
# Academic Analysis
# -----------------------------------------------------

st.divider()

st.header("Academic Performance Analysis")

left, right = st.columns(2)

with left:
    st.plotly_chart(
        academic_distribution(filtered_df),
        use_container_width=True,
    )

with right:

    chart = correlation_heatmap(filtered_df)

    if chart is not None:
        st.plotly_chart(
            chart,
            use_container_width=True,
        )

# -----------------------------------------------------
# Placement Insights
# -----------------------------------------------------

st.divider()

st.header("Placement Insights")

left, right = st.columns(2)

with left:

    st.plotly_chart(
        gender_chart(filtered_df),
        use_container_width=True,
    )

with right:

    st.plotly_chart(
        degree_chart(filtered_df),
        use_container_width=True,
    )

left, right = st.columns(2)

with left:

    st.plotly_chart(
        workex_chart(filtered_df),
        use_container_width=True,
    )

with right:

    st.plotly_chart(
        specialization_chart(filtered_df),
        use_container_width=True,
    )

# -----------------------------------------------------
# Salary Analytics
# -----------------------------------------------------

st.divider()

st.header("Salary Analytics")

left, right = st.columns(2)

salary_chart = salary_distribution(filtered_df)

if salary_chart is not None:

    with left:

        st.plotly_chart(
            salary_chart,
            use_container_width=True,
        )

salary_degree = salary_degree_chart(filtered_df)

if salary_degree is not None:

    with right:

        st.plotly_chart(
            salary_degree,
            use_container_width=True,
        )

salary_gender = salary_gender_chart(filtered_df)

if salary_gender is not None:

    st.plotly_chart(
        salary_gender,
        use_container_width=True,
    )

# -----------------------------------------------------
# Employability Analysis
# -----------------------------------------------------

st.divider()

st.header("Employability Analysis")

left, right = st.columns(2)

with left:

    st.plotly_chart(
        employability_chart(filtered_df),
        use_container_width=True,
    )

emp_salary = employability_salary_chart(filtered_df)

if emp_salary is not None:

    with right:

        st.plotly_chart(
            emp_salary,
            use_container_width=True,
        )

# -----------------------------------------------------
# Monthly Placement Trend
# -----------------------------------------------------

st.divider()

st.header("Placement Timeline")

monthly = monthly_offers_chart(filtered_df)

if monthly is not None:

    st.plotly_chart(
        monthly,
        use_container_width=True,
    )

else:

    st.info("No monthly placement data available.")

# -----------------------------------------------------
# Summary Tables
# -----------------------------------------------------

st.divider()

st.header("Summary Tables")

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "College",
        "Company",
        "Degree",
        "Work Experience",
    ]
)

with tab1:

    st.dataframe(
        college_summary(filtered_df),
        use_container_width=True,
        hide_index=True,
    )

with tab2:

    st.dataframe(
        company_summary(filtered_df),
        use_container_width=True,
        hide_index=True,
    )

with tab3:

    st.dataframe(
        degree_summary(filtered_df),
        use_container_width=True,
        hide_index=True,
    )

with tab4:

    st.dataframe(
        workex_summary(filtered_df),
        use_container_width=True,
        hide_index=True,
    )

# -----------------------------------------------------
# Additional Summary Tables
# -----------------------------------------------------

tab5, tab6, tab7 = st.tabs(
    [
        "Gender",
        "Specialisation",
        "Batch",
    ]
)

with tab5:

    st.dataframe(
        gender_summary(filtered_df),
        use_container_width=True,
        hide_index=True,
    )

with tab6:

    st.dataframe(
        specialization_summary(filtered_df),
        use_container_width=True,
        hide_index=True,
    )

with tab7:

    st.dataframe(
        batch_summary(filtered_df),
        use_container_width=True,
        hide_index=True,
    )

# -----------------------------------------------------
# Top Salary Students
# -----------------------------------------------------

st.divider()

st.header("Top Salary Records")

top_table = top_salary_students(filtered_df)

if len(top_table):

    st.dataframe(
        top_table,
        use_container_width=True,
        hide_index=True,
    )

else:

    st.info("No salary records available.")

# -----------------------------------------------------
# Top Salary Dashboard Table
# -----------------------------------------------------

dashboard_table = top_salary_table(filtered_df)

if not dashboard_table.empty:

    st.download_button(
        "Download Top Salary Records",
        dashboard_table.to_csv(index=False),
        "top_salary_records.csv",
        "text/csv",
    )

# -----------------------------------------------------
# Data Quality Dashboard
# -----------------------------------------------------

st.divider()

st.header("Data Quality Dashboard")

validation = validate_dataset(filtered_df)

summary = validation["Summary"]

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Quality Score",
    f'{validation["Quality Score"]} / 100'
)

c2.metric(
    "Duplicate Rows",
    summary["Duplicate Rows"]
)

c3.metric(
    "Missing Values",
    summary["Missing Values"]
)

c4.metric(
    "Missing Columns",
    summary["Missing Columns"]
)

st.divider()

left, right = st.columns(2)

with left:

    st.subheader("Dataset Validation")

    st.write("**Dataset Empty** :", summary["Dataset Empty"])

    st.write("**Invalid Status** :", summary["Invalid Status"])

    st.write("**Invalid Dates** :", summary["Invalid Dates"])

    st.write("**Invalid Company Mapping** :", summary["Invalid Company"])

    st.write("**Invalid Batch Values** :", summary["Invalid Batch"])

with right:

    st.subheader("Salary Validation")

    salary = validation["Salary Validation"]

    st.write(
        "Placed Students Missing Salary :",
        salary["Placed Missing Salary"],
    )

    st.write(
        "Negative Salary Records :",
        salary["Negative Salary"],
    )

    st.write(
        "Unplaced Students Having Salary :",
        salary["Unplaced With Salary"],
    )

# -----------------------------------------------------
# Missing Values
# -----------------------------------------------------

missing = validation["Missing Values"]

if not missing.empty:

    st.subheader("Missing Values")

    st.dataframe(
        missing,
        use_container_width=True,
        hide_index=True,
    )

# -----------------------------------------------------
# Invalid Percentage Records
# -----------------------------------------------------

st.subheader("Percentage Validation")

st.dataframe(
    validation["Invalid Percentages"],
    use_container_width=True,
    hide_index=True,
)

# -----------------------------------------------------
# Raw Dataset
# -----------------------------------------------------

st.divider()

st.header("Dataset Explorer")

search = st.text_input(
    "Search Dataset"
)

display_df = filtered_df.copy()

if search:

    search = search.lower()

    mask = display_df.astype(str).apply(
        lambda col: col.str.lower().str.contains(search)
    )

    display_df = display_df[
        mask.any(axis=1)
    ]

st.dataframe(
    display_df,
    use_container_width=True,
    height=500,
)

# -----------------------------------------------------
# Dataset Statistics
# -----------------------------------------------------

st.divider()

st.header("Dataset Statistics")

stats = pd.DataFrame({

    "Metric": [

        "Total Records",

        "Total Columns",

        "Placed Students",

        "Not Placed Students",

        "Average Salary",

        "Highest Salary",

        "Lowest Salary",

        "Placement Rate"

    ],

    "Value": [

        len(filtered_df),

        len(filtered_df.columns),

        metrics["Placed Students"],

        metrics["Unplaced Students"],

        metrics["Average Salary"],

        metrics["Highest Salary"],

        metrics["Lowest Salary"],

        metrics["Placement Rate"]

    ]

})

st.dataframe(
    stats,
    use_container_width=True,
    hide_index=True,
)

# -----------------------------------------------------
# Download Dataset
# -----------------------------------------------------

st.divider()

st.header("Export Data")

csv = display_df.to_csv(index=False)

st.download_button(

    label="Download Filtered Dataset",

    data=csv,

    file_name="filtered_placement_data.csv",

    mime="text/csv",

)

# -----------------------------------------------------
# Footer
# -----------------------------------------------------

st.divider()

st.caption(
    "College Placement Intelligence Dashboard"
)

st.caption(
    "Developed using Streamlit • Pandas • Plotly"
)