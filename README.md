
# Team Availability Tracker

A Flask and SQLite web application for managing team members and tracking their availability status.

## Features

- Add team members with their names and roles
- Track availability as **Available**, **Busy**, or **Away**
- Update a member’s status
- Record the time of the latest status update
- Store team data in an SQLite database

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS

## Project Structure

```text
Team Availability Tracker/
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    └── style.css
```

The `team.db` database file is created automatically when the application runs.

## Installation and Setup

1. Clone or download this repository.
2. Open the project folder in a terminal.
3. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

   On Windows PowerShell:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

4. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

5. Run the application:

   ```bash
   python app.py
   ```

6. Open the local URL shown in the terminal in your web browser.

## Purpose

This project provides a simple way to view and update team availability, helping teams keep track of who is available, busy, or away.
