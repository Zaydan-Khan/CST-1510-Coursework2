# C-WORLD
### Wildlife Response and Rehabilitation Management System

C-WORLD is a Python-based wildlife observation and rehabilitation management application developed using Streamlit, SQLite and pandas.

The application focuses on cetacean and marine mammal observations, providing tools for exploring historical wildlife records, managing registered cases, viewing data analytics and interacting with an AI-powered marine biology assistant.

## Features

- **User Authentication:** User registration and login with bcrypt password hashing.
- **Historical Data Explorer:** Search, sort, update and delete historical NOAA observation records.
- **Interactive Dashboard:** Visualise species distributions, age classes, sex information, missing values and data-quality indicators.
- **Wildlife Case Management:** Create, view, update and delete registered wildlife cases.
- **AI Assistant:** Ask questions about cetaceans, marine biology and summaries of the application's database.
- **SQLite Database:** Store user accounts, historical records and registered wildlife cases.

## Dataset

The project uses the NOAA East Coast Bottlenose Dolphin dataset covering 2017–2019.

The original Excel dataset is processed to retain the following fields:

- National Database Number
- Common Name
- Observation Date
- Sex
- Age Class
- Observation Status

The data is cleaned and exported into CSV format before being loaded into the SQLite database.

**Data source:** NOAA Fisheries.  
[NOAA Fisheries](https://www.fisheries.noaa.gov/)

## Technologies

- Python
- Streamlit
- pandas
- SQLite
- bcrypt
- Plotly / Streamlit visualisation components
- OpenAI Python client
- Groq API
- pytest

## Project Structure

```text
project/
│
├── app_model/
│   ├── __init__.py
│   ├── ai.py
│   ├── db.py
│   ├── models.py
│   ├── records.py
│   ├── schema.py
│   ├── session.py
│   └── users.py
│
├── data/
│   └── raw.csv
│
├── pages/
│   ├── 1_Data.py
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   └── 4_Ask_AI.py
│
├── tests/
│   └── test_records.py
│
├── main.py
├── fetch_data.py
├── load_data.py
├── requirements.txt
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate into the project directory:

```bash
cd project
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure the AI API key.

Create a `.streamlit` folder and add a `secrets.toml` file containing:

```toml
AI_API_KEY = "YOUR_GROQ_API_KEY"
```

Do not commit this file or expose your API key publicly.

## Running the Application

If the database has not yet been initialised, prepare and load the dataset:

```bash
python3 fetch_data.py
python3 load_data.py
```

Then start the application:

```bash
streamlit run main.py
```

## Running Tests

Run the automated tests from the project directory:

```bash
python3 -m pytest tests/ -v
```

The test suite covers historical record operations and registered wildlife case management.

## Security

- Passwords are hashed using bcrypt.
- SQL queries use parameterised values.
- API credentials are stored using Streamlit secrets.
- Sensitive database and configuration files are excluded through `.gitignore`.

## Future Improvements

Potential future developments include:

- Integration of additional cetacean datasets.
- More detailed wildlife tracking and case histories.
- Improved record-level AI querying.
- Additional data visualisations and analytical tools.
- Deployment for wider access.

## Author

Developed as an individual coursework project for CST1510 – Introduction to AI and Data Science.
