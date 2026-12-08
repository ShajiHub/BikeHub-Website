# Put BikeHub online (PythonAnywhere)

PythonAnywhere has a free plan that runs Django. These steps take about 15 minutes.
The menus on their site can change a little over time, but the steps stay the same.

## 1. Get the code onto the server

Create a free account at https://www.pythonanywhere.com, open a **Bash console** and run:

```bash
git clone https://github.com/ShajiHub/BikeHub-Website.git
cd BikeHub-Website/final
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 2. Set up the database and static files

```bash
export DJANGO_DEBUG=False
export DJANGO_ALLOWED_HOSTS=yourname.pythonanywhere.com
python manage.py migrate
python manage.py seed_bikes
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

## 3. Create the web app

1. Open the **Web** tab and click **Add a new web app**.
2. Choose **Manual configuration** and the same Python version as your virtual environment.
3. Under **Virtualenv**, enter the path, for example `/home/yourname/BikeHub-Website/final/venv`.
4. Under **Static files**, add URL `/static/` with directory `/home/yourname/BikeHub-Website/final/staticfiles`.
5. Add URL `/media/` with directory `/home/yourname/BikeHub-Website/final/media`.

## 4. Edit the WSGI file

On the Web tab, open the **WSGI configuration file**, delete everything, and paste:

```python
import os
import sys

path = "/home/yourname/BikeHub-Website/final"
if path not in sys.path:
    sys.path.append(path)

os.environ["DJANGO_SETTINGS_MODULE"] = "bikeWebsiteProj.settings"
os.environ["DJANGO_DEBUG"] = "False"
os.environ["DJANGO_ALLOWED_HOSTS"] = "yourname.pythonanywhere.com"
os.environ["DJANGO_SECRET_KEY"] = "paste-a-long-random-string-here"

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

Make a secret key in the Bash console with:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## 5. Reload

Click **Reload** on the Web tab and visit `https://yourname.pythonanywhere.com`.

## When something goes wrong

* Look at the **error log** link on the Web tab. The last lines tell you what broke.
* "DisallowedHost": the address is missing from `DJANGO_ALLOWED_HOSTS`.
* No styles: check the `/static/` mapping and run `collectstatic` again.
