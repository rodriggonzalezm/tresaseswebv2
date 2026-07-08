web: python manage.py migrate && python manage.py bootstrap_site && python manage.py collectstatic --noinput && gunicorn tresases_epico.wsgi:application --bind 0.0.0.0:$PORT
