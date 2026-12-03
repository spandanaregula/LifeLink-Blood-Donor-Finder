
# ❤️ LifeLink – Blood Donor Finder
🚀 **Live Demo:** https://lifelink-blood-donor-finder-mmcp.onrender.com

📂 **GitHub Repository:** https://github.com/spandanaregula/LifeLink-Blood-Donor-Finder
LifeLink is a web-based Blood Donor Finder application developed usingPython Flask and PostgreSQL (Supabase). It helps users find available blood donors based on blood group, city, and donor name.

## 🎯 Project Objective

The main objective of LifeLink is to connect people who need blood with willing blood donors through a simple and user-friendly web application.

## ✨ Features

- User Registration and Login
- Donor Profile Management
- Search Donors by Blood Group
- Search Donors by City
- Search Donors by Donor Name
- Combined Search Filters
- Admin Login
- Admin Dashboard
- Blood Group Statistics
- Donor Record Management
- Delete Donor with Confirmation
- Responsive User Interface

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| HTML | Webpage Structure |
| CSS | Website Styling |
| JavaScript | Frontend Interactions |
| Python | Backend Programming |
| Flask | Web Framework |
|  Python Flask and PostgreSQL (Supabase)| Database |

## 📂 Project Structure

```text
LifeLink/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── static/
│   ├── style.css
│   └── script.js
│
└── templates/
    ├── base.html
    ├── index.html
    ├── register.html
    ├── login.html
    ├── dashboard.html
    ├── find_donors.html
    ├── admin_login.html
    └── admin.html
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/spandanaregula/LifeLink-Blood-Donor-Finder.git
```

### 2. Open Project Folder

```bash
cd LifeLink-Blood-Donor-Finder
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run Application

```bash
python app.py
```

### 7. Open in Browser

```text
http://127.0.0.1:5000
```

## 🔍 Donor Search Example

Users can search donors using:

- Blood Group: B+
- City: Chennai
- Donor Name: Regula

## 🔐 Privacy and Security

- Donor contact information should only be disclosed with informed consent and appropriate access controls.
- Configure a secure Flask secret key using environment variables.
- Change demo admin credentials before deployment.
- Do not upload database files containing personal donor information.

## 🚀 Future Enhancements

- Email Notifications
- Location-Based Donor Search
- Password Reset
- OTP Verification
- Emergency Blood Request Notifications

## 👩‍💻 Project

**Project Name:** LifeLink – Blood Donor Finder

**Developed Using:** Python Flask and PostgreSQL (Supabase)

---

❤️ Connecting willing donors with people who need help.
