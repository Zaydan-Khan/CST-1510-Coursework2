
import sqlite3
from openai import OpenAI
import streamlit as st
from app_model.db import DB_PATH


def get_database_context():

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    context = "Here is the current data stored in the C-WORLD database:\n"

    # Find all database tables
    cursor.execute("""
        SELECT name FROM sqlite_master
        WHERE type='table'
    """)

    tables = cursor.fetchall()

    for table in tables:

        table_name = table[0]

        # Do not expose user account information
        if table_name in ["users", "sqlite_sequence"]:
            continue

        safe_table = '"' + table_name.replace('"', '""') + '"'

        # Get the number of records
        cursor.execute(f"SELECT COUNT(*) FROM {safe_table}")
        record_count = cursor.fetchone()[0]

        context += f"\nTABLE: {table_name}\n"
        context += f"Total records: {record_count}\n"

        # Get column information
        cursor.execute(f"PRAGMA table_info({safe_table})")
        columns = cursor.fetchall()

        for column in columns:

            column_name = column[1]
            column_type = column[2].upper()

            safe_column = '"' + column_name.replace('"', '""') + '"'

            context += f"\nColumn: {column_name}\n"

            # Summarise text columns
            if "CHAR" in column_type or "TEXT" in column_type:

                cursor.execute(
                    f"SELECT COUNT(DISTINCT {safe_column}) "
                    f"FROM {safe_table}"
                )

                unique_count = cursor.fetchone()[0]

                if unique_count <= 20:

                    cursor.execute(
                        f"SELECT {safe_column}, COUNT(*) "
                        f"FROM {safe_table} "
                        f"GROUP BY {safe_column} "
                        f"ORDER BY COUNT(*) DESC"
                    )

                    values = cursor.fetchall()

                    context += "Value counts: " + str(values) + "\n"

                else:
                    context += f"Distinct values: {unique_count}\n"

            # Summarise numeric columns
            elif "INT" in column_type or "REAL" in column_type or "NUM" in column_type:

                cursor.execute(
                    f"SELECT MIN({safe_column}), MAX({safe_column}) "
                    f"FROM {safe_table}"
                )

                minimum, maximum = cursor.fetchone()

                context += f"Minimum: {minimum}, Maximum: {maximum}\n"

    connection.close()

    return context


def get_ai_response(messages):

    client = OpenAI(
        api_key=st.secrets["AI_API_KEY"],
        base_url="https://api.groq.com/openai/v1"
    )

    # Get information from the actual C-WORLD database
    database_context = get_database_context()

    # Give the AI instructions and the database information
    ai_messages = [
        {
            "role": "system",
            "content": """
            You are the C-WORLD marine biology assistant.

            Answer questions about cetaceans, marine mammals,
            wildlife conservation and biology.

            You also have access to summaries of the actual
            C-WORLD database.

            Use the database information to answer questions
            about its records, species, age classes, sex,
            observation status and other available fields.

            Only give numerical answers supported by the
            database information. If the information is
            insufficient to answer a question, say so.

            Do not invent database records or statistics.
            """
        },
        {
            "role": "system",
            "content": database_context
        }
    ]

    # Add the conversation history
    ai_messages.extend(messages[1:])

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=ai_messages
    )

    return response.choices[0].message.content
