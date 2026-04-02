# 🎨 PJ Gaga-a — Personal Portfolio

A personal portfolio website for **Prince Joseph Gaga-a**, a Graphics Designer, built with Django and deployed on PythonAnywhere.

---

## 📋 Table of Contents

- [About](#about)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Local Setup](#local-setup)
- [PythonAnywhere Deployment](#pythonanywhere-deployment)
- [Environment Variables](#environment-variables)
- [Contact](#contact)

---

## About

This is a full-stack personal portfolio showcasing the background, skills, projects, education, and contact information of Prince Joseph Gaga-a — a Graphics Designer with a passion for visual storytelling, brand identity, and typography.

---

## Features

- **Home** — Hero section with name, title, tagline, and a scrolling ticker
- **About** — Background, career goals, and areas of interest
- **Skills** — Skills grouped by category with visual progress bars and proficiency levels
- **Projects** — Project listing with descriptions, tools used, image thumbnails, GitHub and live links, and a lightbox modal
- **Education** — Timeline of academic formation
- **Contact** — Contact form that saves messages to the database, plus social links

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Django |
| Frontend | HTML5, Django Templates, Bootstrap 5.1, Font Awesome 6 |
| Fonts | Bebas Neue, Cormorant Garamond, DM Mono (Google Fonts) |
| Database | SQLite (local) / MySQL (PythonAnywhere) |
| Hosting | PythonAnywhere |
| Static Files | Django `staticfiles` |
| Media Files | Django `MEDIA_ROOT` |

---

## Project Structure

```
princeportfolio/
├── myportfolio/
│   ├── static/
│   │   └── myportfolio/
│   │       ├── css/
│   │       │   └── style.css
│   │       ├── js/
│   │       │   └── main.js
│   │       └── images/
│   │           └── profile.jpg
│   ├── templates/
│   │   └── myportfolio/
│   │       ├── base.html
│   │       ├── home.html
│   │       ├── about.html
│   │       ├── skills.html
│   │       ├── projects.html
│   │       ├── education.html
│   │       └── contact.html
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── manage.py
└── requirements.txt


---

## Local Setup

### Prerequisites

- Python 3.10+
- pip

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/PrinceJoseph2k2/Portfolio
cd Portfolio

# 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Apply migrations
python manage.py migrate

# 5. Create a superuser (for admin access)
python manage.py createsuperuser

# 6. Collect static files
python manage.py collectstatic

# 7. Run the development server
python manage.py runserver
```

Visit `http://127.0.0.1:8000` in your browser.

---

## PythonAnywhere Deployment

### 1. Upload Your Code

Upload your project via **Files** tab or clone from GitHub using a Bash console:

```bash
git clone https://github.com/PrinceJoseph2k2/Portfolio
```

### 2. Create a Virtual Environment

```bash
mkvirtualenv --python=/usr/bin/python3.10 myportfolio-env
pip install -r requirements.txt
```

### 3. Configure the Web App

1. Go to the **Web** tab → **Add a new web app**
2. Select **Manual configuration** → **Python 3.10**
3. Set the **Source code** path to `/home/your-username/your-repo-name`
4. Set the **Working directory** to `/home/your-username/your-repo-name`

### 4. WSGI Configuration

Click on the WSGI config file link in the Web tab and replace its contents with:

```python
import os
import sys

path = '/home/your-username/your-repo-name'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'your_project_name.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

### 5. Static Files

In the **Web** tab under **Static files**, add:

| URL | Directory |
|---|---|
| `/static/` | `/home/your-username/your-repo-name/staticfiles/` |
| `/media/` | `/home/your-username/your-repo-name/media/` |

Then run:

```bash
python manage.py collectstatic
```

### 6. settings.py (Production)

Make sure your `settings.py` includes:

```python
DEBUG = False

ALLOWED_HOSTS = ['your-username.pythonanywhere.com']

STATIC_URL = '/static/'
STATIC_ROOT = '/home/your-username/your-repo-name/staticfiles/'

MEDIA_URL = '/media/'
MEDIA_ROOT = '/home/your-username/your-repo-name/media/'
```

### 7. Reload the App

Click the **Reload** button on the Web tab. Your site will be live at:

```
https://your-username.pythonanywhere.com
```

---

## Environment Variables

For production, avoid hardcoding sensitive values. Use a `.env` file with `python-decouple` or `django-environ`:

| Variable | Description |
|---|---|
| `SECRET_KEY` | Django secret key |
| `DEBUG` | Set to `False` in production |
| `ALLOWED_HOSTS` | Your PythonAnywhere domain |
| `DATABASE_URL` | Database connection string (if using MySQL) |

---

## Models

| Model | Description |
|---|---|
| `Skill` | Name, category, level (Beginner/Intermediate/Advanced/Expert), icon |
| `Project` | Title, description, technologies, image, GitHub link, live link |
| `Education` | Institution, degree, field of study, start/end year, description |
| `SocialLink` | Platform name, URL, Font Awesome icon class |
| `ContactMessage` | Name, email, subject, message (saved from contact form) |

---

## Contact

**Prince Joseph Gaga-a**
- 📧 Email: [princejosephgagaa19@gmail.com](mailto:princejosephgagaa19@gmail.com)
- 🌐 Portfolio: [your-username.pythonanywhere.com](https://your-username.pythonanywhere.com)

---

© 2026 Prince Joseph Gaga-a