# Employee Management System (EM Tracker — sample)

HRMS / employee-management module for employee records and movements: section transfers, long leave, TRF and satellite transfers.

> This is a cleaned-up sample version of a workplace project. It uses demo data only — no company or employee data is included. In production this ran with Microsoft SQL Server and Waitress; this sample uses SQLite so anyone can run it locally.

## Features
- Employee master records
- Section transfers and satellite transfers
- Long-leave tracking
- TRF (transfer request) records
- Employee search by name, section and status
- API endpoint so a mobile app can read employee data

## Tech used
- Python
- Flask (Waitress in production)
- HTML, CSS, JavaScript
- Kotlin mobile app integration (API side shown here)
- Microsoft SQL Server (SQLite in this sample)

## Run locally
```bash
pip install -r requirements.txt
python app.py
```
Then open http://127.0.0.1:5000

For production-style serving with Waitress:
```bash
waitress-serve --port=5000 app:app
```

## Database
Main table: `employees` (id, name, section, status, joined_on)
See `schema.sql` for the full structure.

## What I learned
- Modelling employee movements as separate records, not overwriting history
- Building an API that a Kotlin mobile app can consume
- Validating transfer/leave data before saving

## Author
Abhishek Manoj — Software Engineer, Kerala, India
LinkedIn: https://www.linkedin.com/in/abhishek-manoj-918495448/
GitHub: https://github.com/abhishek-manoj-dev
