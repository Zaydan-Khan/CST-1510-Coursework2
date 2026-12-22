
"""
pages/1_Data.py - View, search, sort, edit and delete historical NOAA records.
"""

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
from app_model.session import require_login


st.set_page_config(page_title="Data", layout="wide")

require_login()

st.title("Historical NOAA Data")

conn = connect_database()

try:

    df = get_all_records(conn)

except Exception:

    conn.close()

    st.info(
        "The database has no historical data yet. "
        "Run python load_data.py in the terminal first."
    )

    st.stop()


# Search

left, right = st.columns([1, 2])

columns = get_columns(conn)

search_column = left.selectbox(
    "Search in column",
    columns
)

search_text = right.text_input("Contains")

if search_text:

    df = search_records(
        conn,
        search_column,
        search_text
    )


# Sort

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


# Display

st.caption(
    f"Showing {len(df)} of {count_records(conn)} records"
)

st.dataframe(
    df,
    hide_index=True,
    use_container_width=True
)


# Edit and delete

st.divider()

st.subheader("Manage Historical Records")

if len(df) > 0:

    record_ids = df["row_id"].tolist()

    selected_id = st.selectbox(
        "Select a record to edit or delete",
        record_ids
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
                value="" if current_value is None else str(current_value),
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

            st.success("Record updated successfully!")

            st.rerun()

    st.divider()

    st.subheader("Delete Record")

    confirm_delete = st.checkbox(
        f"I confirm that I want to permanently delete record #{selected_id}"
    )

    if st.button(
        "Delete Selected Record",
        type="primary",
        disabled=not confirm_delete
    ):

        delete_record(conn, selected_id)

        st.success("Record deleted successfully!")

        st.rerun()

else:

    st.info("No records available to edit or delete.")

conn.close()
