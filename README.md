# Django Portfolio — setup and hosting guide

A responsive, admin-managed personal portfolio built with Django, SQLite, HTML, CSS and Bootstrap. The layout takes visual inspiration from ThemeWagon's SmartEDU (clean education-style sections, strong hero, cards and responsive navigation), but the portfolio templates and CSS here are custom. The SmartEDU template page describes its own Bootstrap 4.1.1 design and assets: https://themewagon.com/themes/free-html5-education-website-template-smartedu/

## Features
- All public portfolio content is managed through Django Admin.
- Edit your name, role, headline, biography, contact details, social links, résumé and profile/hero images.
- Add, edit, reorder and remove skills, projects (with relevant images), services, experience and education.
- Contact form saves submissions to the admin panel; it does not send email.
- SQLite only. Uploaded images and résumé files are stored under `media/`.
- Responsive Bootstrap front end.

## 1. Requirements
- Windows 10/11, macOS or Linux
- Python 3.10–3.13 (recommended: Python 3.12)
- Internet connection for installing packages and loading Bootstrap/Bootstrap Icons/Google Fonts CDN resources

Check Python in CMD:
```bat
py --version
```
If that command is not found, install Python from https://www.python.org/downloads/ and tick **Add python.exe to PATH** during installation.

## 2. Run locally on Windows (CMD)
1. Extract the ZIP file.
2. Open CMD and move into the extracted project folder. Example:
```bat
cd %USERPROFILE%\\Downloads\\django_portfolio
```
3. Create and activate a virtual environment:
```bat
py -m venv .venv
.venv\\Scripts\\activate
```
4. Install dependencies:
```bat
python -m pip install --upgrade pip
pip install -r requirements.txt
```
5. Create the SQLite tables:
```bat
python manage.py migrate
```
6. Create your private admin login:
```bat
python manage.py createsuperuser
```
Enter a username, email (optional) and strong password. Password characters will not appear while typing.
7. Start the development server:
```bat
python manage.py runserver
```
8. Open:
- Portfolio: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/

Stop the server with `Ctrl + C`.

## 3. Add your own content
Log in at `/admin/`. Start with **Site profile** and save your details and profile picture. Then add Skills, Projects, Services, Experiences and Education. Project images and profile images are uploaded from your computer. Set project URLs and social URLs to complete links beginning with `https://`.

All the public-facing information comes from the database. If a section has no records, it displays a small prompt or is hidden. Do not edit Python files just to update your biography, images or projects.

## 4. Host free using PythonAnywhere (SQLite)
PythonAnywhere supports SQLite and provides a free web-app option. Its free tier has limits (including limited CPU/storage, one web app, and account/app expiry rules); check its current terms before relying on it for a permanent public portfolio. Free-tier outbound internet is restricted. See:
- Free account limits: https://help.pythonanywhere.com/pages/FreeAccountsFeatures/
- SQLite/database notes: https://help.pythonanywhere.com/pages/KindsOfDatabases/
- Django hosting overview: https://www.pythonanywhere.com/details/django_hosting

### A. Create account and upload
1. Create a free account at https://www.pythonanywhere.com/.
2. Open **Files** and upload this ZIP, then use a **Bash** console to unzip it into your home directory. Or upload the extracted project files.
3. Example Bash commands (change the folder name if yours differs):
```bash
cd ~
unzip django_portfolio.zip
cd django_portfolio
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
If Python 3.12 is not available for your account, select an available Python version supported by the Django 5.2 release and use that version consistently.

### B. Configure production settings
Set environment variables in the Bash session before running Django commands:
```bash
export DJANGO_DEBUG=False
export DJANGO_SECRET_KEY='replace-this-with-a-long-random-secret'
export DJANGO_ALLOWED_HOSTS='YOURUSERNAME.pythonanywhere.com'
```
Generate a strong secret key with:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```
Copy the generated value into the `DJANGO_SECRET_KEY` value above. Do not publish it or commit it to Git.

Run:
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

### C. Create the web app
1. Open the **Web** tab in PythonAnywhere.
2. Choose **Add a new web app** → **Manual configuration** → the Python version matching your virtual environment.
3. Set **Source code** and **Working directory** to the full path of your extracted `django_portfolio` folder, for example `/home/YOURUSERNAME/django_portfolio`.
4. In the **Virtualenv** field, enter `/home/YOURUSERNAME/django_portfolio/.venv`.
5. Open the WSGI configuration file shown on the Web tab. Replace its contents with:
```python
import os
import sys

path = '/home/YOURUSERNAME/django_portfolio'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'portfolio_project.settings'
os.environ['DJANGO_DEBUG'] = 'False'
os.environ['DJANGO_SECRET_KEY'] = 'PASTE_YOUR_GENERATED_SECRET_KEY'
os.environ['DJANGO_ALLOWED_HOSTS'] = 'YOURUSERNAME.pythonanywhere.com'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```
Replace `YOURUSERNAME` and the secret key with your real values.
6. In the Web tab → **Static files**, add:
   - URL: `/static/`  Directory: `/home/YOURUSERNAME/django_portfolio/staticfiles`
   - URL: `/media/`   Directory: `/home/YOURUSERNAME/django_portfolio/media`
7. Click **Reload** on the Web tab. Visit `https://YOURUSERNAME.pythonanywhere.com/`.
8. Open `/admin/` and sign in. Add your Site profile, images and portfolio content.

### D. Important media/database backup
SQLite and uploaded files are stored on the server. Periodically download `db.sqlite3` and the `media/` folder from the Files page. Do not delete them during code updates. PythonAnywhere free accounts have storage and lifecycle limits; check the current Free Accounts page. This project deliberately does not use PostgreSQL or MySQL.

## 5. Updating your portfolio after hosting
- Open `https://YOURUSERNAME.pythonanywhere.com/admin/`.
- Update content and upload new pictures directly there.
- For code changes, upload/replace the relevant code files, then click **Reload** in the Web tab.
- Back up `db.sqlite3` and `media/` before replacing project files.

## 6. Security checklist
- Use a strong, unique admin password.
- Keep `DJANGO_DEBUG=False` on hosting.
- Use a private generated `DJANGO_SECRET_KEY`.
- Keep `DJANGO_ALLOWED_HOSTS` limited to your actual host.
- Do not share your admin login.
- Back up your SQLite database and uploaded media regularly.
- Use HTTPS and keep Django/dependencies updated.

## 7. Troubleshooting
- **`py` is not recognized:** reinstall Python and enable “Add Python to PATH”, or use `python`.
- **`No module named django`:** activate `.venv` and run `pip install -r requirements.txt`.
- **Images do not show locally:** install Pillow, check the image was uploaded in Admin, and ensure `media/` exists.
- **Admin CSS missing on hosting:** run `python manage.py collectstatic --noinput` and verify the `/static/` mapping.
- **DisallowedHost:** add the exact hosted domain to `DJANGO_ALLOWED_HOSTS` and the WSGI environment variable, then reload.
- **Changes not visible:** hard-refresh the browser and click Reload on the hosting Web tab.

## Project structure
```text
django_portfolio/
├── manage.py
├── requirements.txt
├── db.sqlite3              # created after migrate; do not commit
├── portfolio_project/
├── core/
├── templates/
│   ├── base.html
│   └── core/home.html
├── static/css/style.css
├── media/                  # created when you upload pictures
└── README.md
```
