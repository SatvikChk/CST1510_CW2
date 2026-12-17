# CST1510_CW2
<div align="center">

# Earthquake Data Dashboard

**The purpose of my application is to allow users to register, log in and explore earthquake information through an interactive dashboard**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

</div>

---

## Screenshots

### Dashboard

<img src="docs/screenshot-dashboard.png" alt="Earthquake data dashboard" width="800">

### Registration

<img src="docs/screenshot-register.png" alt="User registration page" width="800">

---

## About

This application provides a tool for exploring and analyzing data relating to earthquakes. Anyone with an interest in earthquakes (for example students and scientists) can sign up to use this application. Filters can then be used to select specific earthquakes based on criteria such as size, importance, depth, and whether a tsunami occurred. Graphical displays are then provided to enable users to recognize any trends and analyse data.

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – full CRUD using parameterised queries
- **Data page** – filters, metrics and charts built with Streamlit
- **External data** – fetched and loaded automatically from *(API / CSV / web)*

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/SatvikChk/CST1510_CW2.git
cd your-repo
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```


## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to explore, filter and chart the data.
3. Add, edit or delete records.
4. Open the **Chat AI** page to ask questions about the data.

## Project Structure

```text
CST1510_CW2/
├── main.py              # Streamlit entry point (login / home)
├── pages/
│   ├── 1_Data.py        # Data dashboard and CRUD
│   └── 2_Chat_AI.py     # AI chat assistant
├── app_model/
│   ├── db.py            # Database connection
│   ├── schema.py        # Table definitions
│   ├── users.py         # User registration and login
│   └── records.py       # CRUD functions for records
├── DATA/                # Raw data and SQLite file
├── fetch_data.py        # Downloads data from the source
├── load_data.py         # Cleans data and loads it into SQLite
├── .streamlit/
│   └── secrets.toml     # API keys (not committed)
├── requirements.txt
├── .gitignore
└── README.md
```

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and redirect logged-out users to the login page.

## Author

**Satvik Cheekati** · M01122067 · [GitHub](https://github.com/your-username)
Built for **CST1510**, Middlesex University.

## Acknowledgements
- **Libraries:** [requests](https://docs.python-requests.org/en/latest/index.html),  [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)