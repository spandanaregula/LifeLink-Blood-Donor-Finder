# LifeLink – Blood Donor Finder

A beginner-friendly Flask + SQLite capstone project.

## Features
- User registration and login
- Donor profile create/update
- Blood-group and city-wise donor search
- Availability toggle
- Donor contact details shown only to signed-in users
- Responsive dashboard and homepage

## Run locally (Windows)
1. Install Python 3.
2. Open this folder in VS Code.
3. Open Terminal and run:

```powershell
python -m venv venv
.\venv\Scripts\Activate
pip install -r requirements.txt
python app.py
```

4. Open `http://127.0.0.1:5000` in your browser.

The SQLite database `blood_donor.db` is created automatically on first run.

## Important before deployment
- Change `app.secret_key` to a strong secret stored in an environment variable.
- Use HTTPS and a production WSGI server.
- Add consent, privacy policy, data deletion and verification processes before real-world use.
- This educational project is not a medical service. Donor eligibility and compatibility must be checked by healthcare professionals.
