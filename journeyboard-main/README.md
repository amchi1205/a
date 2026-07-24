# JourneyBoard

A crowd-sourced travel planning web application developed for the Oregon State University CS 467 Capstone Project.

## Features

- User registration and login
- Create and manage travel experiences
- Search experiences by keyword and location
- Community ratings
- User-created trip collections

## Local Development

1. Create and activate a Python virtual environment if desired.

2. Navigate to root respository
```bash
cd ..
```

3. Install dependencies (from root repository):
```bash
python3 install -r requirements.txt
```

4. Navigate to backend folder
```bash
cd backend
```

5. Run the app:

```bash
python3 run.py
```

6. Open the app in your browser at:

```bash
http://127.0.0.1:8000
```

7. Functional Routes:
```bash
http://127.0.0.1:8000/api/health

http://127.0.0.1:8000/

http://127.0.0.1:8000/search
```

## Current Backend Structure

```text
├── backend/
│   ├── app/
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── experience.py
│   │   │   ├── rating.py
│   │   │   ├── trip.py
│   │   │   └── user.py
│   │   │
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── health.py
│   │   │   └── pages.py
│   │   │
│   │   ├── static/
│   │   │   ├── css/
│   │   │   │   └── styles.css
│   │   │   └── js/
│   │   │       └── main.js
│   │   │
│   │   ├── templates/
│   │   │   ├── base.html
│   │   │   ├── home.html
│   │   │   └── search.html
│   │   │
│   │   ├── __init__.py
│   │   ├── config.py
│   │   └── extensions.py
│   │
│   └── run.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Team

Bang Hoang, Lam Phung, Andrew Chi, Angela Koval
