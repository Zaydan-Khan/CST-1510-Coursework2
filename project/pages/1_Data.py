
"""
pages/1_Data.py - View, search, sort, edit and delete historical NOAA records.
"""

import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import (
    count_records,
    get_all_records,
    get_columns,
    search_records,
    update_record,
    delete_record
)
from app_model.models import HistoricalStranding
from app_model.session import require_login


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(page_title="Data", layout="wide")

require_login()

st.title("Historical NOAA Data")
st.write("Explore and manage historical bottlenose dolphin records.")


# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------

conn = connect_database()

try:
    df = get_all_records(conn)

except Exception as error:

    conn.close()

    st.error(
        "Could not retrieve historical records. "
        "Check that the database has been initialised."
    )

    st.stop()


# --------------------------------------------------
# SEARCH
# --------------------------------------------------

st.subheader("Search Historical Records")

left, right = st.columns([1, 2])

columns = get_columns(conn)

search_column = left.selectbox(
    "Search in column",
    columns
)

search_text = right.text_input("Search for a value")

if search_text:

    df = search_records(
        conn,
        search_column,
        search_text
    )


# --------------------------------------------------
# SORT
# --------------------------------------------------

if not df.empty:

    sort_column = st.selectbox(
        "Sort by",
        df.columns
    )

    largest_first = st.checkbox(
        "Descending order",
        value=True
    )

    df = df.sort_values(
        sort_column,
        ascending=not largest_first
    )


# --------------------------------------------------
# DISPLAY DATA
# --------------------------------------------------

st.divider()
st.subheader("NOAA Records")

st.caption(
    f"Showing {len(df)} of {count_records(conn)} historical records"
)

st.dataframe(
    df,
    hide_index=True,
    use_container_width=True
)


# --------------------------------------------------
# SELECT AND REPRESENT A HISTORICAL STRANDING
# --------------------------------------------------

st.divider()
st.subheader("Historical Stranding Profile")

if not df.empty:

    record_ids = df["row_id"].tolist()

    selected_id = st.selectbox(
        "Select a NOAA record",
        record_ids,
        key="profile_record"
    )

    selected_record = df[
        df["row_id"] == selected_id
    ].iloc[0]

    # Convert missing values into readable text.
    def safe_text(value):
        if value is None or pd.isna(value):
            return "Not recorded"

        return str(value)

    # Create an object using the HistoricalStranding class.
    historical_record = HistoricalStranding(
        species=safe_text(selected_record["Common Name"]),
        date=safe_text(selected_record["Observation Date"]),
        location="Not recorded in imported dataset",
        database_number=safe_text(
            selected_record["National Database Number"]
        ),
        sex=safe_text(selected_record["Sex"]),
        age_class=safe_text(selected_record["Age Class"])
    )

    # Use the class method to display the record identity.
    st.info(historical_record.display_info())

    col1, col2, col3 = st.columns(3)

    col1.metric("Species", historical_record.species)
    col2.metric("Sex", historical_record.sex)
    col3.metric("Age Class", historical_record.age_class)

    st.write("**Observation Date:**", historical_record.date)
    st.write("**Database Number:**", historical_record.database_number)
    st.write("**Location:**", historical_record.location)


# --------------------------------------------------
# EDIT HISTORICAL RECORDS
# --------------------------------------------------

st.divider()
st.subheader("Edit Historical Records")

if not df.empty:

    record_ids = df["row_id"].tolist()

    selected_id = st.selectbox(
        "Select a record to edit",
        record_ids,
        key="edit_record"
    )

    selected_record = df[
        df["row_id"] == selected_id
    ].iloc[0]

    st.write(f"Editing record #{selected_id}")

    with st.form("edit_record_form"):

        updated_values = {}

        for column in columns:

            current_value = selected_record[column]

            updated_values[column] = st.text_input(
                column,
                value=(
                    ""
                    if current_value is None or pd.isna(current_value)
                    else str(current_value)
                ),
                key=f"edit_{selected_id}_{column}"
            )

        save_button = st.form_submit_button("Save Changes")

        if save_button:

            for column, value in updated_values.items():

                if value == "":
                    value = None

                update_record(
                    conn,
                    selected_id,
                    column,
                    value
                )

            conn.close()

            st.success("Record updated successfully!")
            st.rerun()


# --------------------------------------------------
# DELETE HISTORICAL RECORDS
# --------------------------------------------------

st.divider()
st.subheader("Delete Historical Records")

if not df.empty:

    confirm_delete = st.checkbox(
        f"I confirm that I want to permanently delete record #{selected_id}",
        key="confirm_delete"
    )

    if st.button(
        "Delete Selected Record",
        type="primary",
        disabled=not confirm_delete
    ):

        delete_record(conn, selected_id)

        conn.close()

        st.success("Record deleted successfully!")
        st.rerun()

else:

    st.info("No records available to edit or delete.")


# --------------------------------------------------
# CLOSE DATABASE CONNECTION
# --------------------------------------------------

conn.close()
