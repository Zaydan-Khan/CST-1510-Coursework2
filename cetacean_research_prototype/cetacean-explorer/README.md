# Cetacean Explorer

A Streamlit starter application for a personal cetacean biodiversity, evolution, ecology, and computational biology reference.

## Important scientific note
The included CSV is a **small starter sample**, not a complete or authoritative list of all living cetacean species. Some fields are broad summaries. Confirm taxonomy, measurements, distribution, and conservation status with current cited authorities before relying on them academically. The app intentionally labels simple analyses and identification filters as exploratory.

## Requirements
Python 3.10 or newer recommended. **Biopython is not required for this version.**

## Install and run
Open a terminal in this project folder and run:

```bash
python -m venv .venv
```

Activate the environment:
- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Then:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

## Where to put things
- `app.py`: app navigation and home page
- `pages/`: each application section; edit the matching page file
- `database/db.py`: SQLite setup and database functions
- `data/species.csv`: add/edit species profile rows (keep the header unchanged)
- `analysis/`: future reusable statistical analysis functions
- `models/`: future machine-learning model code
- `assets/`: images and local visual assets (respect licenses)
- `tests/`: automated tests
- `documentation/`: project notes, sources, and data dictionary

On first launch, the app imports `data/species.csv` into `data/cetaceans.sqlite`. If you edit the CSV after the database has already been created, either add records through a future import feature or delete `data/cetaceans.sqlite` while the app is closed so it rebuilds from the CSV. Keep a backup before deleting it.
