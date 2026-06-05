<div align="center">

# 🏢 Django REST APIs — Company & Employee Management

![Django](https://img.shields.io/badge/Django-6.0-092E20?style=for-the-badge&logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django_REST_Framework-3.x-FF1709?style=for-the-badge&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

> 🛠️ **A RESTful API backend** for managing companies and their employees — built with Django REST Framework's powerful ModelViewSet and Router pattern, with a fully browsable auto-generated API.

</div>

---

## ✨ What is this?

**Django REST APIs** is a clean, learning-focused project that demonstrates how to build production-style REST APIs using Django 6.0 and Django REST Framework. It models a **Company → Employee** relationship, exposes full CRUD endpoints via DRF Routers, and includes a custom nested action to fetch all employees under a specific company.

---

## 🌟 Key Features

| 🚀 Feature | 📝 Description |
|---|---|
| 🏢 **Company CRUD** | Create, Read, Update, Delete companies |
| 👷 **Employee CRUD** | Full CRUD for employees linked to companies |
| 🔗 **Nested Lookup** | Fetch all employees of a company via `/companies/{id}/employees/` |
| 🔄 **HyperlinkedSerializer** | Navigable, hypermedia-style API responses |
| 🔐 **DRF Permissions** | Authenticated write, anonymous read-only |
| 🧭 **Auto Router** | DRF DefaultRouter generates all URL patterns automatically |
| 🖥️ **Django Admin** | Manage Companies & Employees via built-in admin panel |
| ⚡ **JSON Only** | Configured with `JSONRenderer` for clean API responses |

---

## 🛠️ Tech Stack

| 🔧 Layer | 📦 Technology |
|---|---|
| 🐍 Language | Python 3.14 |
| 🌐 Framework | Django 6.0 |
| 🔌 API Layer | Django REST Framework 3.x |
| 🗄️ Database | SQLite (file-based, zero config) |
| 🔑 Auth | Django built-in auth + DRF permissions |
| 🧭 Routing | DRF DefaultRouter |

---

## 📁 Project Structure

```
Django-Rest-APIs/
├── 📂 company/                        # 🏗️ Django project config
│   ├── ⚙️  settings.py               # App settings, DRF config, DB
│   ├── 🔗 urls.py                    # Root URL dispatcher
│   ├── 👁️  views.py                  # Simple home/test JSON view
│   ├── 🚀 wsgi.py
│   └── ⚡ asgi.py
├── 📂 apis/                           # 🔌 Core REST API app
│   ├── 📐 models.py                  # Company & Employee models
│   ├── 🔗 urls.py                    # Router-based URL registration
│   ├── 👁️  views.py                  # ModelViewSet + custom action
│   ├── 🔄 serilizers.py              # HyperlinkedModelSerializers
│   ├── 🛡️  admin.py                  # Admin panel registration
│   └── 📂 migrations/               # DB migrations (0001, 0002)
├── 🗄️  db.sqlite3                    # SQLite database
└── 🔧 manage.py                      # Django management CLI
```

---

## 🔌 API Endpoints

Base URL: `http://localhost:8000/api/v1/`

### 🏢 Companies — `/api/v1/companies/`

| Method | Endpoint | 📝 Description |
|---|---|---|
| `GET` | `/api/v1/companies/` | 📋 List all companies |
| `POST` | `/api/v1/companies/` | ➕ Create a new company |
| `GET` | `/api/v1/companies/{id}/` | 🔍 Get a company by ID |
| `PUT` | `/api/v1/companies/{id}/` | ✏️ Update a company |
| `PATCH` | `/api/v1/companies/{id}/` | 🩹 Partially update a company |
| `DELETE` | `/api/v1/companies/{id}/` | 🗑️ Delete a company |
| `GET` | `/api/v1/companies/{id}/employees/` | 👷 Get all employees of a company |

### 👷 Employees — `/api/v1/emps/`

| Method | Endpoint | 📝 Description |
|---|---|---|
| `GET` | `/api/v1/emps/` | 📋 List all employees |
| `POST` | `/api/v1/emps/` | ➕ Create a new employee |
| `GET` | `/api/v1/emps/{id}/` | 🔍 Get an employee by ID |
| `PUT` | `/api/v1/emps/{id}/` | ✏️ Update an employee |
| `PATCH` | `/api/v1/emps/{id}/` | 🩹 Partially update an employee |
| `DELETE` | `/api/v1/emps/{id}/` | 🗑️ Delete an employee |

### 🏠 Other

| Method | Endpoint | 📝 Description |
|---|---|---|
| `GET` | `/home/` | 🟢 Simple JSON health-check view |
| `GET` | `/admin/` | 🖥️ Django Admin Panel |

---

## 📐 Data Models

### 🏢 Company

| Field | Type | 📝 Notes |
|---|---|---|
| `id` | AutoField | 🔑 Primary key |
| `name` | CharField | Max 20 chars |
| `depts` | IntegerField | Number of departments |
| `location` | CharField | Max 50 chars |
| `about` | TextField | Company description |
| `type` | CharField | Choices: `IT` / `ME` / `GOV` |
| `date` | DateTimeField | Auto-set on save |
| `active` | BooleanField | Default: `True` |

### 👷 Employee

| Field | Type | 📝 Notes |
|---|---|---|
| `id` | AutoField | 🔑 Primary key |
| `ename` | CharField | Employee name |
| `eage` | IntegerField | Age |
| `dept` | CharField | Department name |
| `phone` | CharField | 10-digit phone |
| `email` | CharField | Email address |
| `position` | CharField | Choices: `Manager (GM)` / `Software Developer (SDE)` |
| `company` | ForeignKey | 🔗 Links to `Company` (CASCADE delete) |

---

## ⚙️ Configuration

### 🔐 DRF Permissions (in `settings.py`)

```python
REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.DjangoModelPermissionsOrAnonReadOnly'
    ],
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer'
    ]
}
```

- 🔓 **Anonymous users** → read-only (GET)
- 🔐 **Authenticated users** → full CRUD (POST, PUT, PATCH, DELETE)

---

## 🚀 Getting Started

### 📋 Prerequisites

- ✅ Python 3.10+
- ✅ pip

---

### 1️⃣ Clone & Set Up Virtual Environment

```bash
git clone https://github.com/Pruthviraj-Patil-1434/Django-Rest-APIs.git
cd Django-Rest-APIs

python -m venv venv
source venv/bin/activate      # 🐧 Linux / macOS
venv\Scripts\activate         # 🪟 Windows
```

### 2️⃣ Install Dependencies

```bash
pip install django djangorestframework
```

### 3️⃣ Apply Migrations

```bash
python manage.py migrate
```

### 4️⃣ Create a Superuser (for Admin & Write Access)

```bash
python manage.py createsuperuser
```

### 5️⃣ Run the Server

```bash
python manage.py runserver
```

🎉 API is live at: **🌐 `http://localhost:8000/api/v1/`**
🖥️ Admin panel at: **🌐 `http://localhost:8000/admin/`**

---

## 🗺️ Relationship Diagram

```
Company (1) ──────────────────── (Many) Employee
   │                                      │
   ├── name, location, type, active       ├── ename, eage, dept
   ├── depts, about                       ├── phone, email, position
   └── date (auto)                        └── company_id (FK → Company)
```

---

## 🧪 Running Tests

```bash
python manage.py test
```

---

## 📚 Reference Documentation

- 🐍 [Django 6.0 Docs](https://docs.djangoproject.com/en/6.0/)
- 🔌 [Django REST Framework](https://www.django-rest-framework.org/)
- 🧭 [DRF Routers](https://www.django-rest-framework.org/api-guide/routers/)
- 🔄 [DRF Serializers](https://www.django-rest-framework.org/api-guide/serializers/)
- 👁️ [DRF ViewSets](https://www.django-rest-framework.org/api-guide/viewsets/)

---

<div align="center">

🐍 Built with Django & Django REST Framework | Learning Project

</div>
