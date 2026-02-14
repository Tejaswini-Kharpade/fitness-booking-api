<h2 align="center"> Fitness Booking API</h2>

<div align="center">

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![SQLite](https://img.shields.io/badge/sqlite-%2307405e?style=for-the-badge&logo=sqlite&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-black?style=for-the-badge&logo=jwt.io)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-4F337A?style=for-the-badge&logo=sqlalchemy)

</div>


FastAPI implementation with JWT authentication, class management, and booking system.

<h3>📋 Features</h3>

- JWT Authentication (Signup/Login/Protected routes)
- Class Management (Create/View upcoming classes)
- Booking System (Slot validation & deduction)
- Error Handling (Overbooking, auth failures, validation)
- Auto-generated Swagger Documentation
- SQLite Database with sample data

<h3>🛠️ Tech Stack</h3>

- FastAPI (API Framework)
- SQLAlchemy (ORM)
- SQLite (Database)
- JWT (Authentication)
- Pydantic (Validation)

## Getting Started

### Prerequisites

- Python 3.9+
- Git

1️⃣ Clone the Repository
<div>
<pre style="font-size: 1.2em;">
git clone https://github.com/Tejaswini-Kharpade/fitness-booking-api.git
cd fitness-booking-api
  
</pre>
</div>

2️⃣ Install Dependencies
<div>
<pre style="font-size: 1.2em;">
pip install fastapi uvicorn sqlalchemy "pydantic[email]" "python-jose[cryptography]" python-multipart pyjwt

  
</pre>
</div>

3️⃣ Run Server
<div>
<pre style="font-size: 1.2em;">
uvicorn main:app --reload --port 8000

  
</pre>
</div>

4️⃣ Access API

- Swagger Docs: http://localhost:8000/docs
- Swagger Redoc: http://localhost:8000/redoc


## 🔐 Authentication Flow
<div>
<pre style="font-size: 1.2em;">
1. Signup (create user)
curl -X POST "http://localhost:8000/users/signup" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Tejaswini",
    "email": "teju@test.com", 
    "password": "password123"
  }'

2. Login (get JWT token)
curl -X POST "http://localhost:8000/users/login" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "teju@test.com",
    "password": "password123"
  }'
### Copy "access_token" from response
  
</pre>
</div>


## API Endpoints

| Method | Endpoint      | Authentication | Description             |
| ------ | ------------- | -------------- | ----------------------- |
| POST   | /users/signup | None           | Register new user       |
| POST   | /users/login  | None           | Login and get JWT token |
| POST   | /classes/     | Required       | Create fitness class    |
| GET    | /classes/     | None           | List upcoming classes   |
| POST   | /bookings/    | Required       | Book class slot         |
| GET    | /bookings/    | Required       | View user bookings      |


## API Usage Examples

### 1. Create Fitness Class (requires JWT)
<div>
<pre style="font-size: 1.2em;">
curl -X POST "http://localhost:8000/classes/" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Yoga Flow",
    "dateTime": "2026-02-20T10:00:00Z",
    "instructor": "John Doe",
    "availableSlots": 20
  }'

</pre>
</div>


### Response:
<div>
<pre style="font-size: 1.2em;">
json
{
  "id": 1,
  "name": "Yoga Flow",
  "dateTime": "2026-02-20T10:00:00",
  "instructor": "John Doe",
  "availableSlots": 20
}
 
</pre>
</div>


### 2. Book Class (requires JWT)
<div>
<pre style="font-size: 1.2em;">
curl -X POST "http://localhost:8000/bookings/" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "class_id": 1,
    "client_name": "Tejaswini Kharpade",
    "client_email": "teju@test.com"
  }'
 
</pre>
</div>


### Response:
<div>
<pre style="font-size: 1.2em;">
json
{
  "message": "Booking successful",
  "booking_id": 1,
  "remaining_slots": 19
}
 
</pre>
</div>

### 3. View Bookings (requires JWT)
<div>
<pre style="font-size: 1.2em;">
curl -X GET "http://localhost:8000/bookings/" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
 
</pre>
</div>

### 4. View Classes (public)
<div>
<pre style="font-size: 1.2em;">
curl -X GET "http://localhost:8000/classes/"
 
</pre>
</div>


## 🧪 Sample Data (in fitness.db)

<div>
<pre style="font-size: 1.2em;">
Users:
- teju@test.com (authenticated user)
Classes:
-Yoga Flow (ID: 1, 19 slots remaining)
Bookings:
-Tejaswini Kharpade → Yoga Flow (Class ID: 1)

</pre>
</div>


✅ Tested With
 
- Swagger UI (/docs)
- Thunder Client (VS Code extension)
- cURL commands (above)
- Postman compatible

## Error Handling

- 401 Unauthorized - Invalid/missing JWT
- 404 Not Found - Class doesn't exist
- 400 Bad Request - No slots available / Invalid data
- 422 Validation Error - Missing required fields

⚙️ Environment Variables

| Variable     | Default                | Description                      |
| ------------ | ---------------------- | -------------------------------- |
| DATABASE_URL | sqlite:///./fitness.db | Database connection              |
| SECRET_KEY   | Hardcoded              | JWT secret (production: use env) |

