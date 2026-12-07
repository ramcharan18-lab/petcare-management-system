<div align="center">

# 🐾 Pet Care Management System

### One friendly place to manage pets, people, and the products they need.

A web-based CRUD application built with **FastAPI**, **SQLAlchemy**, **MySQL**, and **Jinja2**.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-powered-009688?logo=fastapi&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-database-4479A1?logo=mysql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?logo=sqlalchemy&logoColor=white)
![Jinja2](https://img.shields.io/badge/Jinja2-templates-B41717?logo=jinja&logoColor=white)

[Getting started](#-get-started) · [Features](#-what-you-can-manage) · [Project layout](#-project-layout) · [Roadmap](#-roadmap)

</div>

---

## 🌿 About

**Pet Care Management System** is a learning project for organizing the everyday details of pet care. Its web interface lets you create, view, update, and remove records for users, pets, and pet products—all backed by a relational MySQL database.

The project brings together a Python API, SQLAlchemy database operations, and Jinja2-rendered pages in one approachable full-stack application.

## ✨ What you can manage

| Area | Details |
| --- | --- |
| 👤 **Users** | Name, email, phone, address, and image URL |
| 🐶 **Pets** | Name, type, breed, age, gender, and image |
| 🛍️ **Products & food** | Product name, category, description, quantity, price, and image |

Each area supports the core **create, read, update, and delete** workflow.

## 🧰 Built with

- **Python** and **FastAPI** for the application and web framework
- **SQLAlchemy** for ORM-based database operations
- **MySQL** for relational data storage, with **PyMySQL** as the driver
- **Jinja2** for dynamic HTML templates
- **HTML5** and **CSS3** for the interface

## 📂 Project layout

```text
petcare-management-system/
├── main.py
├── models.py
├── database.py
├── templates/
│   ├── users.html
│   ├── add_user.html
│   ├── edit_user.html
│   ├── pets.html
│   ├── add_pet.html
│   ├── edit_pet.html
│   ├── products.html
│   ├── add_product.html
│   └── edit_product.html
├── static/
├── requirements.txt
└── README.md
```

## 🚀 Get started

### Prerequisites

- Python 3
- MySQL server
- Git

### 1. Get the code

```bash
git clone https://github.com/ramcharan18-lab/petcare-management-system.git
cd petcare-management-system
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 3. Install dependencies

If `requirements.txt` is configured:

```bash
pip install -r requirements.txt
```

Alternatively, install the packages listed for this project:

```bash
pip install fastapi uvicorn sqlalchemy pymysql jinja2 python-multipart
```

### 4. Configure MySQL

1. Start your MySQL server and create a database for the application.
2. Open `database.py` and configure the connection for your local database.
3. Keep database credentials private; don't commit real passwords or secrets.

### 5. Start the app

```bash
uvicorn main:app --reload
```

Then visit:

- **Application:** [http://127.0.0.1:8000](http://127.0.0.1:8000)
- **API documentation:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## 🗄️ Data at a glance

The application is described as using three main tables:

- **Users:** `user_id`, name, email, password, phone, address, image
- **Pets:** `pet_id`, pet name, type, breed, age, gender, image URL
- **Pets_Products_Food:** `product_id`, product name, category, description, quantity, price, image URL

> **Security note:** The project description includes a password field and lists password hashing and authentication as future improvements. Treat this as a learning project: don't use real user credentials or sensitive personal data unless authentication, password storage, and deployment security have been properly implemented and reviewed.

## 🛣️ Roadmap

Ideas for future development:

- Add a secure user authentication and login flow
- Hash passwords and strengthen security practices
- Track pet adoptions, appointments, and vaccinations
- Add search and filtering
- Build a dashboard with useful statistics

## 🎓 Learning journey

This project is a practical exercise in building with FastAPI, connecting Python to MySQL, using SQLAlchemy for CRUD operations, rendering pages with Jinja2, and structuring a small full-stack application.

## 🙌 Acknowledgements

With thanks to **Balaji Sir**, **Innomatics Research Labs**, and **FullStack Experts Academy** for their guidance and support.

---

<div align="center">

⭐ If you find this project useful, consider giving it a star!

**Built with ❤️ using Python and FastAPI**

</div>
