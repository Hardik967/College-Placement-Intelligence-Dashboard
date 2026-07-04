import pandas as pd
import numpy as np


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
]


def validate_columns(df):
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]

    if missing:
        raise ValueError(
            f"Dataset is missing required columns: {', '.join(missing)}"
        )


def generate_extra_columns(df):
    np.random.seed(42)

    colleges = [
        "ABC Engineering College",
        "National Institute of Technology",
        "City Technical University",
        "Global Institute of Management",
    ]

    companies = [
        "TCS",
        "Infosys",
        "Accenture",
        "Capgemini",
        "Wipro",
        "Deloitte",
        "Cognizant",
        "HCL",
        "IBM",
        "Tech Mahindra",
    ]

    batches = [2022, 2023, 2024]

    df["College"] = np.random.choice(colleges, len(df))
    df["Batch"] = np.random.choice(batches, len(df))

    company_list = []

    for status in df["status"]:
        if status == "Placed":
            company_list.append(np.random.choice(companies))
        else:
            company_list.append("Not Placed")

    df["Company"] = company_list

    application_dates = pd.date_range(
        start="2023-01-01",
        periods=len(df),
        freq="D",
    )

    df["Application_Date"] = application_dates

    offer_dates = []

    for status, app_date in zip(
        df["status"],
        df["Application_Date"],
    ):
        if status == "Placed":
            offer_dates.append(
                app_date + pd.Timedelta(days=np.random.randint(7, 45))
            )
        else:
            offer_dates.append(pd.NaT)

    df["Offer_Date"] = offer_dates

    return df


def clean_data(df):
    numeric_columns = [
        "ssc_p",
        "hsc_p",
        "degree_p",
        "etest_p",
        "mba_p",
        "salary",
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    percentage_columns = [
        "ssc_p",
        "hsc_p",
        "degree_p",
        "etest_p",
        "mba_p",
    ]

    for col in percentage_columns:
        df[col] = df[col].clip(0, 100)

    return df


def load_data(path):
    try:
        df = pd.read_csv(path)

    except FileNotFoundError:
        raise FileNotFoundError(
            "Dataset file not found."
        )

    except pd.errors.EmptyDataError:
        raise ValueError(
            "Dataset is empty."
        )

    except Exception as e:
        raise Exception(
            f"Error reading dataset: {e}"
        )

    validate_columns(df)

    df = clean_data(df)

    df = generate_extra_columns(df)

    return df