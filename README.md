# Django Authentication API (JWT)

Hi 👋
This project is a simple **authentication system** built using **Django**, **Django REST Framework**, and **JWT (JSON Web Tokens)**. I created this project to understand how user authentication works in real-world backend applications.

It includes **user registration**, **login**, and a **protected dashboard API** that can only be accessed after authentication.

---

## 📌 What this project does

* Allows users to **register**
* Allows users to **log in**
* Generates **JWT access tokens** on login
* Protects dashboard routes using JWT authentication

---

## 🧰 Technologies Used

* Python
* Django
* Django REST Framework
* JWT Authentication (Simple JWT)
* SQLite (default Django database)

---

## 📂 Project Structure

```
project_root/
│── manage.py
│── project_name/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│── app_name/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── migrations/
```

---

## ⚙️ How to Run This Project Locally

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2️⃣ Create and activate virtual environment

```bash
python -m venv venv
source venv/bin/activate   # macOS / Linux
venv\Scripts\activate      # Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Apply migrations

```bash
python manage.py migrate
```

### 5️⃣ Start the development server

```bash
python manage.py runserver
```

Server will run at: `http://127.0.0.1:8000/`

---

## 🔐 API Endpoints

### 📝 Register User

**POST** `/api/register/`

```json
{
  "username": "testuser",
  "email": "test@example.com",
  "password": "password123"
}
```

---

### 🔑 Login User

**POST** `/api/login/`

```json
{
  "username": "testuser",
  "password": "password123"
}
```

Response contains JWT access token.

---

### 📊 Dashboard (Protected Route)

**GET** `/api/dashboard/`

Add this header:

```
Authorization: Bearer <access_token>
```

If the token is valid, dashboard data will be returned.

---

## 🧪 Testing the APIs

You can test the APIs using:

* Postman
* Thunder Client
* curl

---

## 🚧 Future Improvements

* Email verification
* Password reset
* User roles and permissions
* Frontend integration (React / Vue)

---

## 🙋‍♂️ About Me

I am learning backend development using Django and DRF. This project helped me understand authentication, JWT, and API security.

---

## ⭐ Support

If you find this project helpful, feel free to give it a ⭐ on GitHub.

Thanks for checking it out!
