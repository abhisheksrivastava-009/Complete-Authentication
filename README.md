# Complete Authentication System

A comprehensive authentication system built with Django, featuring email verification, OTP authentication, enterprise account management, and payment integration.

## Features

- User Authentication
  - Email & Password Registration
  - OTP Verification
  - Password Reset Functionality
  - Email Verification System

- Enterprise Account Management
  - Enterprise-level User Management
  - Custom Permissions
  - Token-based Authentication

- Email Integration
  - OTP Email Templates
  - Password Reset Emails
  - Verification Emails
  - Celery for Asynchronous Email Handling

- Payment System
  - Integrated Payment Processing
  - Payment Transaction Management

## Tech Stack

- Django
- Django REST Framework
- Celery
- Docker
- PostgreSQL (assumed based on Docker setup)

## Project Structure

```
├── accounts_core/         # Core authentication functionality
├── accounts_email/        # Email service integration
├── accounts_enterprise/   # Enterprise account management
├── payments/             # Payment processing system
├── my_auth/             # Main project configuration
├── celery_app.py        # Celery configuration
└── docker-compose.yml   # Docker composition file
```

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd complete_authentication-main
   ```

2. Set up virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # For Unix
   # OR
   .\venv\Scripts\activate   # For Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables (create a .env file):
   ```
   DEBUG=True
   SECRET_KEY=your_secret_key
   DATABASE_URL=your_database_url
   EMAIL_HOST=your_email_host
   EMAIL_PORT=your_email_port
   EMAIL_HOST_USER=your_email
   EMAIL_HOST_PASSWORD=your_email_password
   ```

5. Run migrations:
   ```bash
   python manage.py migrate
   ```

6. Start the development server:
   ```bash
   python manage.py runserver
   ```

7. For Celery workers (in a separate terminal):
   ```bash
   celery -A celery_app worker -l info
   ```

## Docker Deployment

1. Build and run using Docker Compose:
   ```bash
   docker-compose up --build
   ```

## API Endpoints

### Authentication
- POST `/api/auth/register/` - User registration
- POST `/api/auth/login/` - User login
- POST `/api/auth/verify-email/` - Email verification
- POST `/api/auth/password-reset/` - Password reset
- POST `/api/auth/verify-otp/` - OTP verification

### Enterprise
- POST `/api/enterprise/create/` - Create enterprise account
- GET `/api/enterprise/users/` - List enterprise users
- PATCH `/api/enterprise/update/` - Update enterprise settings

### Payments
- POST `/api/payments/process/` - Process payment
- GET `/api/payments/history/` - Payment history

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support, email <abhisheksrivastavaas095@gmail.com> or raise an issue in the repository.

---
Built with by Abhishek Srivastava