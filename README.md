# PG Manage - Facility Management System

A Django-based REST API system for managing Paying Guest (PG) facilities, rooms, and related services.

## 🚀 Features

- **Facility Management**: Create, read, update, and delete facilities
- **Image Upload Support**: Upload facility images with automatic file organization
- **Authentication**: JWT-based authentication system
- **User Management**: Account registration, login, and OTP verification
- **Lodge Management**: Comprehensive lodge and floor management system
- **RESTful API**: Clean, well-structured REST API endpoints

## 🏗️ Project Structure

```
pg_manage/
├── accounts/          # User authentication and management
├── facilities/        # Facility management system
├── lodge/            # Lodge and floor management
├── pg_manage/        # Main project configuration
├── media/            # User uploaded files (images)
├── requirements.txt   # Python dependencies
├── manage.py         # Django management script
└── README.md         # This file
```

## 🛠️ Technology Stack

- **Backend**: Django 5.2.1
- **API**: Django REST Framework 3.16.0
- **Authentication**: JWT (JSON Web Tokens)
- **Database**: MySQL
- **Image Processing**: Pillow 10.4.0
- **Python**: 3.10+

## 📋 Prerequisites

- Python 3.10 or higher
- MySQL 8.0 or higher
- Virtual environment (recommended)

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd pg-manage
```

### 2. Create and Activate Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Linux/Mac
# or
venv\Scripts\activate     # On Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Database Setup
```bash
# Create MySQL database
mysql -u root -p
CREATE DATABASE pg_manage;
CREATE USER 'jeenu'@'localhost' IDENTIFIED BY 'Password1!';
GRANT ALL PRIVILEGES ON pg_manage.* TO 'jeenu'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

### 5. Environment Configuration
Update database settings in `pg_manage/settings.py` if needed:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'pg_manage',
        'USER': 'jeenu',
        'PASSWORD': 'Password1!',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 6. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 8. Start Development Server
```bash
python manage.py runserver
```

The API will be available at: `http://localhost:8000/api/`

## 📚 API Documentation

### Authentication Endpoints

#### User Registration
```http
POST /api/register
Content-Type: application/json

{
    "username": "user@example.com",
    "password": "securepassword123",
    "confirm_password": "securepassword123"
}
```

#### User Login
```http
POST /api/login
Content-Type: application/json

{
    "username": "user@example.com",
    "password": "securepassword123"
}
```

#### OTP Verification
```http
POST /api/verify-otp
Content-Type: application/json

{
    "username": "user@example.com",
    "otp": "123456"
}
```

### Facility Management Endpoints

#### Create Facility
```http
POST /api/create-facility
Content-Type: multipart/form-data

Fields:
- name: string (required)
- type: integer (1=PG, 2=Room)
- description: string (optional)
- image: file (optional, supports JPG, PNG, GIF)
```

**Example Response:**
```json
{
    "id": 5,
    "vid": "FF005",
    "name": "Gym",
    "type": 1,
    "image": "/media/facilities/images/Gym_5.jpg",
    "image_url": "http://localhost:8000/media/facilities/images/Gym_5.jpg",
    "description": "Modern gym facility"
}
```

#### List Facilities
```http
GET /api/facilities
Authorization: Bearer <jwt_token>
```

#### Get Facility Details
```http
GET /api/facilities/{id}/
Authorization: Bearer <jwt_token>
```

### Lodge Management Endpoints

#### Create/Update Lodge
```http
POST /api/create-or-update-lodge
Authorization: Bearer <jwt_token>
Content-Type: application/json

{
    "name": "Lodge Name",
    "address": "Lodge Address",
    "description": "Lodge Description"
}
```

#### Floor Management
```http
POST /api/create-or-update-floor
Authorization: Bearer <jwt_token>

POST /api/reorder-floors
Authorization: Bearer <jwt_token>

DELETE /api/delete-floor
Authorization: Bearer <jwt_token>
```

## 🔐 Authentication

The API uses JWT (JSON Web Tokens) for authentication:

1. **Login** to get access and refresh tokens
2. **Include** the access token in the `Authorization` header:
   ```
   Authorization: Bearer <your_access_token>
   ```
3. **Refresh** tokens when they expire

## 📁 File Upload

### Image Upload Features
- **Supported Formats**: JPG, PNG, GIF, and other standard image formats
- **Automatic Organization**: Files are stored in `media/facilities/images/`
- **Smart Naming**: Automatic file naming (e.g., `Gym_5.jpg`)
- **URL Generation**: Both relative and absolute URLs provided
- **Validation**: Automatic image format validation

### File Storage Structure
```
media/
└── facilities/
    └── images/
        ├── Gym_5.jpg
        ├── Swimming Pool_6.png
        └── ...
```

## 🧪 Testing

### Test Image Upload
```bash
# Create facility with image
curl -X POST http://localhost:8000/api/create-facility \
  -F "name=Gym" \
  -F "type=1" \
  -F "description=Modern gym facility" \
  -F "image=@/path/to/your/image.jpg"

# Create facility without image
curl -X POST http://localhost:8000/api/create-facility \
  -F "name=Swimming Pool" \
  -F "type=2" \
  -F "description=Outdoor swimming pool"
```

### Test Authentication
```bash
# Login
curl -X POST http://localhost:8000/api/login \
  -H "Content-Type: application/json" \
  -d '{"username": "user@example.com", "password": "password123"}'

# Use token for authenticated requests
curl -H "Authorization: Bearer <your_token>" \
  http://localhost:8000/api/facilities
```

## 🔧 Configuration

### Environment Variables
- `DEBUG`: Set to `False` in production
- `SECRET_KEY`: Change in production
- `ALLOWED_HOSTS`: Configure for production deployment
- `DATABASE_*`: Database connection settings

### Media Files
- **Development**: Served automatically by Django
- **Production**: Configure your web server (nginx, Apache) to serve media files

## 🚀 Deployment

### Production Checklist
- [ ] Set `DEBUG = False`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Use environment variables for sensitive data
- [ ] Configure static and media file serving
- [ ] Set up proper database (consider PostgreSQL for production)
- [ ] Configure HTTPS
- [ ] Set up logging
- [ ] Configure backup strategies

### Docker Support
The project includes Docker configuration:
```bash
# Build and run with Docker Compose
docker-compose up --build
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Contact the development team
- Check the documentation

## 🔄 Changelog

### Version 1.0.0
- Initial release
- Facility management system
- Image upload functionality
- JWT authentication
- Lodge and floor management
- RESTful API endpoints

---

**Happy Coding! 🎉** 