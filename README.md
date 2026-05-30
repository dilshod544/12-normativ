12-normativ

Localization (en, uz) va Google OAuth login.

pip install -r requirements.txt
python3 manage.py migrate
python3 manage.py compilemessages
python3 manage.py runserver

Google OAuth: core/settings.py da GOOGLE_CLIENT_ID va GOOGLE_CLIENT_SECRET qo'ying.
Redirect URI: http://127.0.0.1:8000/accounts/google/login/callback/
