# 🚀 Employee Management API

A production-ready **Employee Management REST API** built with **FastAPI**. The application provides secure JWT authentication, role-based authorization, employee management, search, filtering, sorting, and PostgreSQL database integration. It follows a clean architecture and is containerized using Docker for easy development and deployment.

---

## 📌 Features

- 🔐 JWT Authentication
- 👥 Role-Based Access Control (RBAC)
- 🧑‍💼 Employee CRUD Operations
- 🔍 Search Employees
- 🎯 Filter Employees
- ↕️ Sort Employees
- 🔒 Password Hashing (bcrypt)
- 🗄️ PostgreSQL Database
- ⚡ SQLAlchemy ORM
- ✅ Pydantic Validation
- 📖 Interactive Swagger UI
- 📝 Structured Logging
- ⚠️ Custom Exception Handling
- 🐳 Docker & Docker Compose Support

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| FastAPI | Backend Framework |
| Python 3.12+ | Programming Language |
| PostgreSQL | Database |
| SQLAlchemy | ORM |
| Pydantic | Data Validation |
| Passlib (bcrypt) | Password Hashing |
| Python-JOSE | JWT Authentication |
| Uvicorn | ASGI Server |
| Docker | Containerization |

---

## 📂 Project Structure

```
Employee-Management-API
│
├── app
│   ├── api
│   ├── core
│   ├── crud
│   ├── models
│   ├── schemas
│   ├── logger.py
│   ├── dependencies.py
│   ├── exceptions.py
│   └── main.py
│
├── migrations
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/<your-username>/employee-management-api.git

cd employee-management-api
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Configure Environment Variables

Create a `.env` file:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/employee_db
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

### 5️⃣ Run the Application

```bash
uvicorn app.main:app --reload
```

Application:

```
http://127.0.0.1:8000
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

ReDoc:

```
http://127.0.0.1:8000/redoc
```

---

## 🐳 Running with Docker

Build and start the containers:

```bash
docker compose up --build
```

Stop the containers:

```bash
docker compose down
```

---

## 🔑 Authentication

Authenticate using:

```
POST /employees/login
```

Use the returned JWT access token to authorize protected endpoints via the **Authorize** button in Swagger UI.

---

## 📚 API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/employees/login` | Login and get JWT token |

### Employees

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/employees/` | Create Employee |
| GET | `/employees/` | Get All Employees |
| GET | `/employees/{id}` | Get Employee by ID |
| PUT | `/employees/{id}` | Update Employee |
| DELETE | `/employees/{id}` | Delete Employee |

### Search & Filter

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/employees/search` | Search Employees |
| GET | `/employees/filter` | Filter Employees |
| GET | `/employees/sort` | Sort Employees |

---

## 🔒 Role-Based Access Control

The API supports three user roles:

- **Admin**
  - Full access
  - Create employees
  - Update employees
  - Delete employees

- **HR**
  - View employees
  - Update employees
  - Search and filter employees

- **Employee**
  - View their own profile (based on your implemented permissions)

---

## 🧪 Testing the API

Open Swagger UI:

```
http://127.0.0.1:8000/docs
```

1. Login using `/employees/login`
2. Copy the JWT token
3. Click **Authorize**
4. Paste the token
5. Test protected endpoints

---

## 📈 Future Improvements

- Department Management
- Attendance Management
- Leave Management
- Email Notifications
- Profile Picture Upload
- Pagination
- Refresh Tokens
- Unit Testing with Pytest
- CI/CD Pipeline
- Cloud Deployment (AWS, Azure, Railway, Render)

---

## 👨‍💻 Author

**Om Wable**

- GitHub: https://github.com/Omwable11
- LinkedIn: https://www.linkedin.com/in/om-wable-305b46257/

