# Complete `learn_django` Project

# Step 1: Create the project folder

## What are we doing?

We create a folder named `learn_django`.

## Why?

This will be the main folder to work on below code on step-wise.

```bash
mkdir learn_django
cd learn_django
```

---

# Step 2: Create a virtual environment

## What are we doing?

We create an isolated Python environment named `venv`.

## Why?

Django and other packages will remain separate from your system Python and other projects.

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

Your terminal should now show:

```text
(venv) rudra@rudra:~/Desktop/assignment/learn_django$
```

Check Python:

```bash
python --version
```

Expected:

```text
Python 3.12.3
```

---

# Step 3: Install only Django

## What are we doing?

At this point, we install only Django.

## Why?

We have not started developing the REST API yet. Therefore, Django REST Framework is not needed at this step.

```bash
pip install Django==6.0.7
```

Verify:

```bash
python -m django --version
```

Expected:

```text
6.0.7
```

---

# Step 4: Create the Django project

## What are we doing?

We create the Django project configuration package named `config`.

## Why?

`config` will contain project-level files such as:

* `settings.py`
* `urls.py`
* `asgi.py`
* `wsgi.py`

Run:

```bash
django-admin startproject config .
```

The dot means:

> Create the Django project in the current folder.

Your structure becomes:

```text
learn_django/
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py
└── venv/
```

---

# Step 5: Apply Django’s initial migrations

## What are we doing?

We create Django’s default database tables.

## Why?

Django already contains built-in models for:

* Admin
* Users
* Permissions
* Sessions

Run:

```bash
python manage.py migrate
```

This creates:

```text
db.sqlite3
```

---

# Step 6: Run the project

## What are we doing?

We check that the initial Django project works.

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

You should see Django’s default welcome page.

Stop the server using:

```text
Ctrl + C
```

---

# Step 7: Create a small JSON home page

## What are we doing?

We create a normal Django view that returns a small JSON message.

## Why?

This helps us understand how Django returns JSON before starting Django REST Framework.

Create:

```text
config/views.py
```

Add:

```python
from django.http import JsonResponse


def home(request):
    return JsonResponse(
        {
            "message": "Welcome to Mithlesh's Learn Django project"
        }
    )
```

This is deliberately small and personalized.

---

# Step 8: Add the home URL

Open:

```text
config/urls.py
```

At the top, add:

```python
from config.views import home
```

Inside `urlpatterns`, add:

```python
path("", home, name="home"),
```

Your URL list should now contain:

```python
urlpatterns = [
    path("", home, name="home"),
    path("admin/", admin.site.urls),
]
```

## What have we done?

We connected the root URL:

```text
/
```

to the `home()` function.

## Why?

Django needs a URL pattern to determine which view handles the browser request.

Run:

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

Response:

```json
{
  "message": "Welcome to Mithlesh's Learn Django project"
}
```

---

# Step 9: Create the API app

Stop the server:

```text
Ctrl + C
```

Run:

```bash
python manage.py startapp api
```

## What are we doing?

We create a Django app named `api`.

## Why?

The `config` package manages the complete project configuration.

The `api` app will contain:

* Company model
* Employee model
* Serializers
* ViewSets
* API URLs

The structure becomes:

```text
learn_django/
├── api/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
├── config/
├── manage.py
└── venv/
```

---

# Step 10: Install Django REST Framework

## What are we doing?

Now we install Django REST Framework.

## Why?

We are beginning the API part of the project and now need serializers, ViewSets, responses, and routers.

```bash
pip install djangorestframework==3.17.1
```

Verify:

```bash
pip show djangorestframework
```

You should see:

```text
Version: 3.17.1
```

---

# Step 11: Register DRF and the API app

Open:

```text
config/settings.py
```

Find:

```python
INSTALLED_APPS = [
```

At the bottom of that list, add:

```python
"rest_framework",
"api",
```

The relevant part becomes:

```python
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    "rest_framework",
    "api",
]
```

## Why?

Django only loads apps listed in `INSTALLED_APPS`.

Do not add any `REST_FRAMEWORK` permission settings. We are keeping this project small and simple.

---

# Part 1: Complete the Company API

We will first create only the Company table and complete its API from start to end.

We will not create the Employee model yet.

---

# Step 12: Create the Company model

Open:

```text
api/models.py
```

Replace the existing content with:

```python
from django.db import models


class Company(models.Model):
    company_id = models.AutoField(
        primary_key=True
    )

    name = models.CharField(
        max_length=50
    )

    location = models.CharField(
        max_length=50
    )

    about = models.TextField()

    type = models.CharField(
        max_length=50,
        choices=(
            ("AI", "AI"),
            ("Software", "Software"),
            ("Education", "Education"),
        ),
    )

    added_date = models.DateTimeField(
        auto_now=True
    )

    active = models.BooleanField(
        default=True
    )

    def __str__(self):
        return f"{self.name} -- {self.location}"
```

---

## Understanding the Company fields

### Company ID

```python
company_id = models.AutoField(
    primary_key=True
)
```

Django automatically generates:

```text
1
2
3
4
```

`primary_key=True` makes it the unique company identifier.

---

### Company name

```python
name = models.CharField(
    max_length=50
)
```

Stores a short company name, such as:

```text
Mithlesh AI Labs
```

---

### Location

```python
location = models.CharField(
    max_length=50
)
```

Stores:

```text
Delhi, India
```

---

### About

```python
about = models.TextField()
```

Stores a longer company description.

---

### Company type

```python
type = models.CharField(
    max_length=50,
    choices=(
        ("AI", "AI"),
        ("Software", "Software"),
        ("Education", "Education"),
    ),
)
```

The company type must be one of the provided choices.

---

### Added date

```python
added_date = models.DateTimeField(
    auto_now=True
)
```

Django automatically stores the date and time whenever the company is saved.

---

### Active status

```python
active = models.BooleanField(
    default=True
)
```

Stores either:

```text
True
```

or:

```text
False
```

---

### String representation

```python
def __str__(self):
    return f"{self.name} -- {self.location}"
```

Instead of displaying:

```text
Company object (1)
```

the admin page displays:

```text
Mithlesh AI Labs -- Delhi, India
```

---

# Step 13: Create the Company migration

## What are we doing?

We create migration instructions for the Company table.

```bash
python manage.py makemigrations api
```

Expected:

```text
Migrations for 'api':
  api/migrations/0001_initial.py
    + Create model Company
```

Now apply it:

```bash
python manage.py migrate
```

## Why are there two commands?

`makemigrations` creates migration files from model changes.

`migrate` applies those changes to the SQLite database.

---

# Step 14: Register Company in Django Admin

Open:

```text
api/admin.py
```

Add:

```python
from django.contrib import admin

from api.models import Company


admin.site.register(Company)
```

## What are we doing?

We register the Company model with Django Admin.

## Why?

Without registration, Company will not appear on the admin page.

---

# Step 15: Create a superuser

Run:

```bash
python manage.py createsuperuser
```

Example:

```text
Username: mithlesh
Email address: your-valid-email@example.com
Password:
Password (again):
```

Use a strong local password.

Run the server:

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/admin/
```

Log in using the superuser account.

---

# Step 16: Add your Company data

Inside Django Admin, open:

```text
Companies → Add Company
```

Enter:

```text
Name: Mithlesh AI Labs

Location: Delhi, India

About: A learning workspace for Python, Django, backend systems and AI applications.

Type: AI

Active: Checked
```

Save the company.

This makes the project look personalized without using private information.

---

# Step 17: Create the Company serializer

Create:

```text
api/serializers.py
```

Add only the Company serializer:

```python
from rest_framework import serializers

from api.models import Company


class CompanySerializer(
    serializers.HyperlinkedModelSerializer
):
    company_id = serializers.ReadOnlyField()

    class Meta:
        model = Company
        fields = "__all__"
```

## What is a serializer?

It converts a Django model object into API data:

```text
Company object
      ↓
Serializer
      ↓
JSON data
```

It also validates JSON sent by the client before creating or updating a company.

`ModelSerializer` and `HyperlinkedModelSerializer` generate fields from the Django model, and `fields = "__all__"` is the supported shortcut for including every model field. ([Django REST Framework][4])

## Why is `company_id` read-only?

```python
company_id = serializers.ReadOnlyField()
```

Django creates the ID automatically. API users should not provide it manually.

---

# Step 18: Create the Company ViewSet

Open:

```text
api/views.py
```

Replace its content with:

```python
from rest_framework import viewsets

from api.models import Company
from api.serializers import CompanySerializer


class CompanyViewSet(
    viewsets.ModelViewSet
):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
```

## What does `queryset` do?

```python
queryset = Company.objects.all()
```

It tells the API which database records it should manage.

## What does `serializer_class` do?

```python
serializer_class = CompanySerializer
```

It tells the API which serializer should handle Company data.

## Why use `ModelViewSet`?

It automatically provides:

```text
List
Create
Retrieve
Update
Partial update
Delete
```

These correspond to `GET`, `POST`, `PUT`, `PATCH`, and `DELETE`. ([Django REST Framework][5])

---

# Step 19: Create Company API URLs

Create:

```text
api/urls.py
```

Add:

```python
from django.urls import include, path
from rest_framework import routers

from api.views import CompanyViewSet


router = routers.DefaultRouter()

router.register(
    r"companies",
    CompanyViewSet,
)


urlpatterns = [
    path("", include(router.urls)),
]
```

## What is a router?

The router automatically creates Company CRUD URLs.

This registration:

```python
router.register(
    r"companies",
    CompanyViewSet,
)
```

creates routes such as:

```text
/companies/
/companies/1/
```

Routers provide a simple and consistent way to connect ViewSets to URLs. ([Django REST Framework][6])

---

# Step 20: Connect API URLs to the project

Open:

```text
config/urls.py
```

Change the Django URL import from:

```python
from django.urls import path
```

to:

```python
from django.urls import include, path
```

Inside `urlpatterns`, add:

```python
path(
    "api/v1/",
    include("api.urls"),
),
```

Your URLs should contain:

```python
urlpatterns = [
    path("", home, name="home"),
    path("admin/", admin.site.urls),
    path(
        "api/v1/",
        include("api.urls"),
    ),
]
```

Do not add:

```python
path(
    "api-auth/",
    include("rest_framework.urls"),
),
```

---

# Step 21: Test the Company API

Run:

```bash
python manage.py runserver
```

Open the API root:

```text
http://127.0.0.1:8000/api/v1/
```

You should see:

```json
{
  "companies": "http://127.0.0.1:8000/api/v1/companies/"
}
```

Open the Company API:

```text
http://127.0.0.1:8000/api/v1/companies/
```

You should see your company.

Example response:

```json
[
  {
    "company_id": 1,
    "name": "Mithlesh AI Labs",
    "location": "Delhi, India",
    "about": "A learning workspace for Python, Django, backend systems and AI applications.",
    "type": "AI",
    "added_date": "2026-07-19T...",
    "active": true
  }
]
```

At this point, the Company API is complete.

---

# Part 2: Extend the Project with Employee

Now we add Employee without rewriting the complete Company code.

---

# Step 22: Add the Employee model

Open:

```text
api/models.py
```

Do not remove the Company model.

Below the Company class, add:

```python
class Employee(models.Model):
    name = models.CharField(
        max_length=100
    )

    email = models.CharField(
        max_length=50
    )

    address = models.CharField(
        max_length=200
    )

    phone = models.CharField(
        max_length=10
    )

    about = models.TextField()

    position = models.CharField(
        max_length=50,
        choices=(
            (
                "Software Engineer II",
                "Software Engineer II",
            ),
            (
                "Backend Engineer",
                "Backend Engineer",
            ),
            (
                "AI Engineer",
                "AI Engineer",
            ),
        ),
    )

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
    )

    def __str__(self):
        return self.name
```

---

## Why use `ForeignKey`?

```python
company = models.ForeignKey(
    Company,
    on_delete=models.CASCADE,
)
```

It creates this relationship:

```text
One Company
    |
    ├── Employee 1
    ├── Employee 2
    └── Employee 3
```

Each employee belongs to one company.

---

## Why use `CASCADE`?

```python
on_delete=models.CASCADE
```

When a company is deleted, its employees are also deleted.

---

# Step 23: Create the Employee migration

Run:

```bash
python manage.py makemigrations api
```

Expected:

```text
Migrations for 'api':
  api/migrations/0002_employee.py
    + Create model Employee
```

Apply it:

```bash
python manage.py migrate
```

Now the database contains both:

```text
Company
Employee
```

---

# Step 24: Register Employee in Admin

Open:

```text
api/admin.py
```

Change:

```python
from api.models import Company
```

to:

```python
from api.models import Company, Employee
```

Below the existing Company registration, add:

```python
admin.site.register(Employee)
```

The file now registers both models, but we added them one at a time.

---

# Step 25: Add your Employee data

Run:

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/admin/
```

Go to:

```text
Employees → Add Employee
```

Enter:

```text
Name: Mithlesh Upadhyay

Email: mithlesh@example.com

Address: Delhi, India

Phone: 0000000000

About: Software Engineer II working with Python, Django, FastAPI, PostgreSQL, Redis, Kafka and RAG.

Position: Software Engineer II

Company: Mithlesh AI Labs -- Delhi, India
```

The email and phone above are demo values, so you do not expose private contact information in the public repository.

---

# Step 26: Add the Employee serializer

Open:

```text
api/serializers.py
```

Change:

```python
from api.models import Company
```

to:

```python
from api.models import Company, Employee
```

Below `CompanySerializer`, add:

```python
class EmployeeSerializer(
    serializers.HyperlinkedModelSerializer
):
    id = serializers.ReadOnlyField()

    class Meta:
        model = Employee
        fields = "__all__"
```

## Why `fields = "__all__"`?

It automatically includes:

```text
id
name
email
address
phone
about
position
company
```

We do not need to write each field manually.

---

# Step 27: Add the Employee ViewSet

Open:

```text
api/views.py
```

Change:

```python
from api.models import Company
```

to:

```python
from api.models import Company, Employee
```

Change:

```python
from api.serializers import CompanySerializer
```

to:

```python
from api.serializers import (
    CompanySerializer,
    EmployeeSerializer,
)
```

Below `CompanyViewSet`, add:

```python
class EmployeeViewSet(
    viewsets.ModelViewSet
):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
```

The Company ViewSet remains unchanged.

We only extended the file by adding Employee support.

---

# Step 28: Add Employee API URLs

Open:

```text
api/urls.py
```

Change:

```python
from api.views import CompanyViewSet
```

to:

```python
from api.views import (
    CompanyViewSet,
    EmployeeViewSet,
)
```

Below the Company router registration, add:

```python
router.register(
    r"employees",
    EmployeeViewSet,
)
```

The router now contains:

```python
router.register(
    r"companies",
    CompanyViewSet,
)

router.register(
    r"employees",
    EmployeeViewSet,
)
```

---

# Step 29: Test the Employee API

Run:

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/api/v1/
```

You should now see:

```json
{
  "companies": "http://127.0.0.1:8000/api/v1/companies/",
  "employees": "http://127.0.0.1:8000/api/v1/employees/"
}
```

Open:

```text
http://127.0.0.1:8000/api/v1/employees/
```

Example response:

```json
[
  {
    "id": 1,
    "name": "Mithlesh Upadhyay",
    "email": "mithlesh@example.com",
    "address": "Delhi, India",
    "phone": "0000000000",
    "about": "Software Engineer II working with Python, Django, FastAPI, PostgreSQL, Redis, Kafka and RAG.",
    "position": "Software Engineer II",
    "company": 1
  }
]
```

The standard Employee CRUD API is now complete.

---

# Part 3: Employees Belonging to One Company

Now we add the custom endpoint shown in the video:

```text
/api/v1/companies/1/employees/
```

---

# Step 30: Import `action` and `Response`

Open:

```text
api/views.py
```

Below:

```python
from rest_framework import viewsets
```

add:

```python
from rest_framework.decorators import action
from rest_framework.response import Response
```

## Why?

`action` adds a custom URL to a ViewSet.

`Response` returns the employee data as an API response.

Routers automatically include ViewSet methods decorated with `@action`. ([Django REST Framework][6])

---

# Step 31: Add the custom employees method

Inside `CompanyViewSet`, below:

```python
serializer_class = CompanySerializer
```

add:

```python
    @action(
        detail=True,
        methods=["get"],
    )
    def employees(self, request, pk=None):
        try:
            company = Company.objects.get(
                pk=pk
            )

            employees = Employee.objects.filter(
                company=company
            )

            serializer = EmployeeSerializer(
                employees,
                many=True,
                context={
                    "request": request,
                },
            )

            return Response(
                serializer.data
            )

        except Company.DoesNotExist:
            return Response(
                {
                    "message": "Company does not exist."
                },
                status=404,
            )
```

Be careful with indentation. This method must remain inside `CompanyViewSet`.

---

## Understanding the custom method

### Custom action

```python
@action(
    detail=True,
    methods=["get"],
)
```

`detail=True` means the endpoint works with one specific company.

For example:

```text
/companies/1/employees/
```

---

### Company ID

```python
def employees(self, request, pk=None):
```

For:

```text
/companies/5/employees/
```

DRF passes:

```python
pk = 5
```

---

### Find the company

```python
company = Company.objects.get(
    pk=pk
)
```

This loads the requested company.

---

### Filter employees

```python
employees = Employee.objects.filter(
    company=company
)
```

This returns only employees belonging to that company.

---

### Why `many=True`?

```python
serializer = EmployeeSerializer(
    employees,
    many=True,
)
```

`employees` may contain multiple employee objects.

Therefore:

```text
One employee       → many=False
Multiple employees → many=True
```

---

### Why pass request context?

```python
context={
    "request": request,
}
```

`HyperlinkedModelSerializer` can use the request while generating hyperlinks.

---

# Step 32: Test the custom endpoint

Open:

```text
http://127.0.0.1:8000/api/v1/companies/1/employees/
```

Expected response:

```json
[
  {
    "id": 1,
    "name": "Mithlesh Upadhyay",
    "email": "mithlesh@example.com",
    "address": "Delhi, India",
    "phone": "0000000000",
    "about": "Software Engineer II working with Python, Django, FastAPI, PostgreSQL, Redis, Kafka and RAG.",
    "position": "Software Engineer II",
    "company": 1
  }
]
```

For a company that does not exist:

```text
http://127.0.0.1:8000/api/v1/companies/999/employees/
```

Response:

```json
{
  "message": "Company does not exist."
}
```

---

# Step 33: Create `requirements.txt`

## What are we doing?

We save the installed package versions.

## Why?

Anyone cloning the GitHub repository can install the same dependencies.

Run while the virtual environment is active:

```bash
pip freeze > requirements.txt
```

Check it:

```bash
cat requirements.txt
```

It should include Django and DRF.

A new developer can install everything using:

```bash
pip install -r requirements.txt
```

Python’s documentation recommends keeping a reproducible way, such as `requirements.txt`, to recreate a virtual environment. ([Python documentation][3])

---

# Step 34: Create `.gitignore`

Create:

```text
.gitignore
```

Add:

```gitignore
# Virtual environments
venv/
.venv/

# Python cache
__pycache__/
*.pyc

# Local database
db.sqlite3

# Environment variables
.env

# Editor settings
.vscode/
.idea/
```

## Why?

We should not upload:

* Virtual environment files
* Cache files
* Local SQLite database
* Secret environment files


---

# Final API Endpoints

| Method | Endpoint                         | Purpose                         |
| ------ | -------------------------------- | ------------------------------- |
| GET    | `/api/v1/companies/`             | Get all companies               |
| POST   | `/api/v1/companies/`             | Create a company                |
| GET    | `/api/v1/companies/1/`           | Get one company                 |
| PUT    | `/api/v1/companies/1/`           | Update complete company         |
| PATCH  | `/api/v1/companies/1/`           | Update selected company fields  |
| DELETE | `/api/v1/companies/1/`           | Delete company                  |
| GET    | `/api/v1/employees/`             | Get all employees               |
| POST   | `/api/v1/employees/`             | Create employee                 |
| GET    | `/api/v1/employees/1/`           | Get one employee                |
| PUT    | `/api/v1/employees/1/`           | Update complete employee        |
| PATCH  | `/api/v1/employees/1/`           | Update selected employee fields |
| DELETE | `/api/v1/employees/1/`           | Delete employee                 |
| GET    | `/api/v1/companies/1/employees/` | Get employees of company 1      |

