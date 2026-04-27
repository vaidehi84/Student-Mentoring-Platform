# Student Mentoring Platform

A full-stack mentoring application built with Django REST Framework, MySQL, Node.js Socket.IO, and Bootstrap.

## Features
- Role-based authentication: Student, Mentor, Admin
- Mentor search and availability
- Booking workflow with session management
- Review and progress tracking
- Real-time notifications via Socket.IO
- Admin dashboard and reporting endpoints

## Setup
1. Open a terminal in the project root.
2. Create a virtual environment and activate it:
   ```powershell
   python -m virtualenv venv
   .\venv\Scripts\activate
   ```
3. Install Python dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Install Node dependencies:
   ```powershell
   npm install
   ```
5. Copy `.env.example` to `.env` and update database credentials.
6. Run migrations:
   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   ```
7. Create admin user:
   ```powershell
   python manage.py createsuperuser
   ```
8. Start Django and Node servers:
   ```powershell
   python manage.py runserver
   npm start
   ```
9. Start the frontend static server:
   ```powershell
   cd frontend
   python -m http.server 3000
   ```

## API Endpoints
- `http://localhost:8000/api/auth/register/`
- `http://localhost:8000/api/auth/login/`
- `http://localhost:8000/api/mentors/`
- `http://localhost:8000/api/bookings/`
- `http://localhost:8000/api/session_records/`
- `http://localhost:8000/api/reviews/`
- `http://localhost:8000/api/progress/`
- `http://localhost:8000/api/notifications/`

## Notes
- MySQL is configured in settings; if you don't have MySQL installed, the project can still run on SQLite by leaving the `.env` values blank.
- Use the admin interface at `http://localhost:8000/admin/`.
- All servers are currently running and ready to use!
