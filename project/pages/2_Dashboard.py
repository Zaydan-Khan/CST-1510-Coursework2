
"""
pages/2_Dashboard.py
====================
C-WORLD Dashboard

Sections:
1. Biological Statistics
2. IT & Database Analytics
3. Cybersecurity & Data Integrity
"""

import streamlit as st
import pandas as pd

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="C-WORLD Dashboard",
    layout="wide"
)

require_login()

st.title("C-WORLD Dashboard")
st.caption(
    "Cetacean Wildlife Observation, Research and Data"
)

# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------

conn = connect_database()

try:
    df = get_all_records(conn)

except Exception as e:
    st.error(f"Unable to retrieve database records: {e}")
    conn.close()
    st.stop()

conn.close()

if df.empty:
    st.info("The historical database is empty.")
    st.stop()


# ==================================================
# SECTION 1: BIOLOGICAL STATISTICS
# ==================================================

ds_tab, cyber_tab, it_tab = st.tabs(["Data Science", "Cyber Security", "IT"])


with ds_tab:

    st.header("Biological Statistics")

    st.caption("Overview of historical NOAA cetacean records.")

    c1, c2, c3 = st.columns(3)

    c1.metric("Historical Records", len(df))

    c2.metric(
        "Species Recorded",
        df["Common Name"].nunique()
    )

    c3.metric(
        "Records with Known Sex",
        df["Sex"].notna().sum()
    )

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Records by Species")
        st.bar_chart(df["Common Name"].value_counts())

    with right:
        st.subheader("Records by Age Class")
        st.bar_chart(df["Age Class"].value_counts())

    st.subheader("Records by Sex")
    st.bar_chart(df["Sex"].value_counts())


# ==================================================
# SECTION 2: IT & DATABASE ANALYTICS
# ==================================================
with it_tab:

    st.divider()

    st.header("IT & Database Analytics")

    st.caption(
        "Technical overview of the C-WORLD database "
        "and its underlying historical dataset."
    )

    # Database metrics

    total_cells = df.size
    missing_cells = df.isna().sum().sum()

    if total_cells > 0:
        completeness = (
            (total_cells - missing_cells) / total_cells
        ) * 100
    else:
        completeness = 0

    it1, it2, it3, it4 = st.columns(4)

    it1.metric(
        "Dataset Columns",
        len(df.columns)
    )

    it2.metric(
        "Total Data Cells",
        f"{total_cells:,}"
    )

    it3.metric(
        "Missing Values",
        f"{missing_cells:,}"
    )

    it4.metric(
        "Data Completeness",
        f"{completeness:.1f}%"
    )

    st.subheader("Database Structure")

    st.write(
        "The following table displays the structure of the "
        "historical dataset, including column names, data types "
        "and the number of non-null values."
    )

    schema_df = pd.DataFrame({
        "Column Name": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Non-Null Records": df.notna().sum().values,
        "Missing Records": df.isna().sum().values
    })

    st.dataframe(
        schema_df,
        use_container_width=True,
        hide_index=True
    )

    # Missing data analysis

    st.subheader("Data Completeness by Field")

    missing_df = pd.DataFrame({
        "Missing Values": df.isna().sum(),
        "Available Values": df.notna().sum()
    })

    st.bar_chart(missing_df)

    # Record volume

    st.subheader("Dataset Distribution")

    st.write(
        "Distribution of records across the different "
        "columns in the dataset."
    )

    st.bar_chart(df.nunique())


# ==================================================
# SECTION 3: CYBERSECURITY & DATA INTEGRITY
# ==================================================
with cyber_tab:

    st.divider()

    st.header("Cybersecurity & Data Integrity")

    st.caption(
        "Monitoring the reliability, consistency and "
        "integrity of records stored in C-WORLD."
    )

    # --------------------------------------------------
    # DUPLICATE RECORD DETECTION
    # --------------------------------------------------

    st.subheader("Duplicate Record Detection")

    duplicate_count = df.duplicated().sum()

    unique_count = len(df) - duplicate_count

    sec1, sec2, sec3 = st.columns(3)

    sec1.metric(
        "Total Records",
        len(df)
    )

    sec2.metric(
        "Unique Records",
        unique_count
    )

    sec3.metric(
        "Duplicate Records",
        duplicate_count
    )

    if duplicate_count > 0:
        st.warning(
            f"Potential data integrity issue: "
            f"{duplicate_count} duplicate records detected."
        )

        st.write("Sample duplicate records:")

        st.dataframe(
            df[df.duplicated(keep=False)].head(10),
            use_container_width=True
        )
    else:
        st.success(
            "No exact duplicate records detected."
        )


# --------------------------------------------------
# DATA VALIDATIONs
# --------------------------------------------------

st.subheader("Data Validation Checks")

validation_results = []

# Check 1: Empty species names

if "Common Name" in df.columns:
    invalid_species = (
        df["Common Name"].isna()
        | df["Common Name"].astype(str).str.strip().eq("")
    ).sum()

    validation_results.append({
        "Validation Check": "Missing or empty species names",
        "Problematic Records": int(invalid_species)
    })

# Check 2: Empty sex values

if "Sex" in df.columns:
    invalid_sex = (
        df["Sex"].notna()
        & ~df["Sex"].astype(str).str.strip().str.lower().isin(
            ["male", "female", "unknown", "m", "f", "u"]
        )
    ).sum()

    validation_results.append({
        "Validation Check": "Unrecognised sex values",
        "Problematic Records": int(invalid_sex)
    })

# Check 3: Empty age class

if "Age Class" in df.columns:
    invalid_age = (
        df["Age Class"].notna()
        & df["Age Class"].astype(str).str.strip().eq("")
    ).sum()

    validation_results.append({
        "Validation Check": "Empty age class values",
        "Problematic Records": int(invalid_age)
    })

validation_df = pd.DataFrame(validation_results)

if not validation_df.empty:

    st.dataframe(
        validation_df,
        use_container_width=True,
        hide_index=True
    )

    total_issues = validation_df[
        "Problematic Records"
    ].sum()

    if total_issues == 0:
        st.success(
            "All implemented validation checks passed."
        )
    else:
        st.warning(
            f"{total_issues} potential data validation "
            "issues detected."
        )


# --------------------------------------------------
# DATA INTEGRITY SCORE
# --------------------------------------------------

st.subheader("Data Integrity Overview")

if total_cells > 0:

    duplicate_rate = (
        duplicate_count / len(df)
    ) * 100

    validation_issue_rate = (
        total_issues / len(df)
    ) * 100

    integrity_score = max(
        0,
        100 - duplicate_rate - validation_issue_rate
    )

else:
    integrity_score = 0

score1, score2 = st.columns(2)

with score1:

    st.metric(
        "Data Integrity Score",
        f"{integrity_score:.1f}/100"
    )

    st.progress(
        int(integrity_score)
    )

with score2:

    st.write("Integrity assessment")

    if integrity_score >= 95:
        st.success("Excellent")
    elif integrity_score >= 80:
        st.info("Good")
    elif integrity_score >= 60:
        st.warning("Needs Attention")
    else:
        st.error("Poor")


# --------------------------------------------------
# SECURITY INFORMATION
# --------------------------------------------------

st.subheader("Application Security")

st.write(
    """
    C-WORLD uses a login-based authentication system
    to restrict access to its dashboard and management
    features.

    The following are important security considerations
    for the application:
    """
)

security_items = {
    "User Authentication":
        "Users must authenticate before accessing protected pages.",

    "Password Protection":
        "Passwords should be stored using secure password hashing, "
        "rather than as plain text.",

    "Database Protection":
        "Database queries should use parameterised SQL statements "
        "to reduce SQL injection risks.",

    "Input Validation":
        "User-submitted records should be checked before being "
        "inserted into the database.",

    "Data Integrity":
        "Database constraints and validation checks help maintain "
        "consistent records.",

    "Session Management":
        "Authenticated sessions should be managed securely, "
        "with appropriate logout functionality."
}

for item, description in security_items.items():
    with st.expander(item):
        st.write(description)


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "C-WORLD | Cetacean Research & Wildlife Data Platform"
)

st.caption(
    "Historical biological records are analysed for "
    "research, database monitoring and data integrity."
)
