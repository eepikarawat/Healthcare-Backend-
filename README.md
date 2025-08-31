# Healthcare Backend API

Django REST Framework backend for healthcare application with JWT authentication, patient/doctor management, and PostgreSQL.

## Setup

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Configure database:**
- Copy `env.example` to `.env`
- Update PostgreSQL credentials in `.env`

3. **Run migrations:**
```bash
python manage.py makemigrations
python manage.py migrate
```

4. **Start server:**
```bash
python manage.py runserver
```

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Register user
- `POST /api/auth/login/` - Login user

### Patients (Authenticated)
- `GET/POST /api/patients/` - List/Create patients
- `GET/PUT/DELETE /api/patients/{id}/` - Patient CRUD

### Doctors (Authenticated)
- `GET/POST /api/doctors/` - List/Create doctors
- `GET/PUT/DELETE /api/doctors/{id}/` - Doctor CRUD

### Mappings (Authenticated)
- `GET/POST /api/mappings/` - List/Create mappings
- `GET/PUT/DELETE /api/mappings/{id}/` - Mapping CRUD
- `GET /api/mappings/patient/{patient_id}/` - Get patient's doctors

### JWT Tokens
- `POST /api/token/` - Get access token
- `POST /api/token/refresh/` - Refresh token

## Features
- JWT Authentication
- Patient & Doctor Management
- Patient-Doctor Relationships
- PostgreSQL Database
- Environment Variables
- Admin Interface
