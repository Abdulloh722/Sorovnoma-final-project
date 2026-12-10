# So'rovnoma (final project)

Bu loyiha Python va Django yordamida yaratilgan ovoz berish va so'rovnoma veb-sayti. Sahifalar HTML va CSS bilan bezatilgan.

**Muallif:** Abdulloh Maxmudov

## Loyiha haqida

Loyihada quyidagi texnologiyalar ishlatilgan:
* Python
* Django
* HTML
* CSS

### Loyiha tuzilishi

```text
Loyha/
├── config/
│   ├── settings.py
│   └── urls.py
└── main/
    ├── templates/
    │   ├── home.html
    │   ├── details.html
    │   ├── results.html
    │   ├── update_question.html
    │   ├── create_question.html
    │   ├── administration.html
    │   └── admin_details.html
    ├── models.py
    ├── urls.py
    ├── views.py
    ├── apps.py
    └── tests.py



1. Download repository:
git clone https://github.com/Abdulloh722/Sorovnoma-final-project.git
cd Sorovnoma-final-project

2. Install required libraries:
pip install django

3. import databases:
python manage.py makemigrations
python manage.py migrate

4. Create Admin (optional)
python manage.py createsuperuser

5. run your server:
python manage.py runserver
