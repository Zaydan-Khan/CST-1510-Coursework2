
"""
pages/3_Manage.py - Add, edit and delete C-WORLD cases.
"""

import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import (
    add_case,
    delete_case,
    get_all_cases,
    update_case
)
from app_model.session import require_login


st.set_page_config(page_title="Manage Cases", layout="wide")

require_login()

st.title("Manage C-WORLD Cases")


conn = connect_database()

cases = get_all_cases(conn)


# Display existing cases

st.subheader("Registered Cases")

if cases.empty:

    st.info("No cases have been registered yet.")

else:

    st.dataframe(
        cases,
        hide_index=True,
        use_container_width=True
    )


add_tab, edit_tab, delete_tab = st.tabs(
    ["Add a Case", "Edit a Case", "Delete a Case"]
)


# Add a case

with add_tab:

    with st.form("add_case_form"):

        species = st.text_input("Species")

        date = st.date_input("Observation Date")

        location = st.text_input("Location")

        condition = st.selectbox(
            "Animal Condition",
            ["Alive", "Dead", "Injured", "Unknown"]
        )

        notes = st.text_area("Additional Notes")

        submitted = st.form_submit_button("Register Case")

    if submitted:

        if not species or not location:

            st.error("Please enter the species and location.")

        else:

            add_case(
                conn,
                species,
                str(date),
                location,
                condition,
                notes
            )

            st.success("Case registered successfully!")

            st.rerun()


# Edit a case

with edit_tab:

    if cases.empty:

        st.info("There are no cases available to edit.")

    else:

        case_id = st.selectbox(
            "Select case ID",
            cases["id"].tolist()
        )

        selected_case = cases[
            cases["id"] == case_id
        ].iloc[0]

        old_notes = selected_case["notes"]

        if pd.isna(old_notes):
            old_notes = ""
        else:
            old_notes = str(old_notes)

        with st.form("edit_case_form"):

            species = st.text_input(
                "Species",
                value=selected_case["species"]
            )

            date = st.date_input(
                "Observation Date",
                value=pd.to_datetime(
                    selected_case["observation_date"]
                ).date()
            )

            location = st.text_input(
                "Location",
                value=selected_case["location"]
            )

            condition_options = [
                "Alive", "Dead", "Injured", "Unknown"
            ]

            condition = st.selectbox(
                "Animal Condition",
                condition_options,
                index=condition_options.index(
                    selected_case["condition"]
                )
            )

            status_options = [
                "Open", "Under Review", "Closed"
            ]

            status = st.selectbox(
                "Case Status",
                status_options,
                index=status_options.index(
                    selected_case["status"]
                )
            )

            notes = st.text_area(
                "Additional Notes",
                value=old_notes
            )

            save = st.form_submit_button("Save Changes")

        if save:

            if not species or not location:

                st.error("Species and location cannot be empty.")

            else:

                update_case(
                    conn,
                    case_id,
                    species,
                    str(date),
                    location,
                    condition,
                    status,
                    notes
                )

                st.success("Case updated successfully!")

                st.rerun()


# Delete a case

with delete_tab:

    if cases.empty:

        st.info("There are no cases available to delete.")

    else:

        delete_id = st.selectbox(
            "Select case ID to delete",
            cases["id"].tolist(),
            key="delete_id"
        )

        sure = st.checkbox("Yes, delete this case permanently.")

        if st.button("Delete Case", disabled=not sure):

            if delete_case(conn, delete_id):

                st.success("Case deleted successfully!")

                st.rerun()

            else:

                st.error("No case found with that ID.")


conn.close()
