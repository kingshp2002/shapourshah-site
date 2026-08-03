# shapourshah-site

وب‌سایت شخصی شاپورشاه — Django 4.2 با سیستم کاربری، پروفایل و منوی غذا.

## پیش‌نیازها

- Python 3.10 یا بالاتر
- pip

## نصب و اجرا

```bash
cd shapourshah-site-main
py -3 -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

سایت روی `http://127.0.0.1:8000/` در دسترس است.

## مسیرهای مهم

| مسیر | توضیح |
|------|-------|
| `/` | صفحه اصلی |
| `/about/` | درباره من |
| `/polls/` | منوی غذا |
| `/register/` | ثبت‌نام |
| `/login/` | ورود |
| `/profile/` | پروفایل کاربر |
| `/admin/` | پنل مدیریت |

## متغیرهای محیطی (برای پروداکشن)

```env
DJANGO_SECRET_KEY=your-secret-key
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

## استقرار

برای استقرار روی هاست لینوکس از Gunicorn + Nginx استفاده کنید:

```bash
python manage.py collectstatic
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```
>>>>>>> 69351bf (V0.0.0)
