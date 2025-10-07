<div align="center">
  <img src="docs/logo.png" alt="Travelify Logo" width="200">
  
  # Travelify - Comprehensive Travel Platform
  
  [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
  [![Flutter](https://img.shields.io/badge/Flutter-3.0.0+-blue.svg?logo=flutter)](https://flutter.dev/)
  [![Django](https://img.shields.io/badge/Django-4.2+-green.svg?logo=django)](https://www.djangoproject.com/)
  [![Python](https://img.shields.io/badge/Python-3.9+-blue.svg?logo=python)](https://www.python.org/)
  [![PostgreSQL](https://img.shields.io/badge/PostgreSQL-14+-blue.svg?logo=postgresql)](https://www.postgresql.org/)
  
  [![Android](https://img.shields.io/badge/Android-v0.0.0-3DDC84?logo=android&logoColor=white)](https://www.android.com/)
  [![iOS](https://img.shields.io/badge/iOS-v0.0.0-000000?logo=apple&logoColor=white)](https://www.apple.com/ios/)
  [![Status](https://img.shields.io/badge/Status-In%20Development-orange)](https://github.com/tariqsaidofficial/travelify)
  [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](https://github.com/tariqsaidofficial/travelify/pulls)
  [![GitHub stars](https://img.shields.io/github/stars/tariqsaidofficial/travelify?style=social)](https://github.com/tariqsaidofficial/travelify/stargazers)
  
  ### An integrated mobile application that combines travel services (hotel booking), e-commerce, and digital services in one platform.
  
  [View Demo](https://github.com/tariqsaidofficial/travelify#readme) | [Documentation](/docs/travelify_technical_doc.md) | [Report Bug](https://github.com/tariqsaidofficial/travelify/issues) | [Request Feature](https://github.com/tariqsaidofficial/travelify/issues/new)
  
  <br/>
  
  <img src="docs/App%20Screenshot%20.jpg" alt="Travelify App Screenshot" width="100%">
  
  <br/>
  
  <a href="#"><img src="https://upload.wikimedia.org/wikipedia/commons/3/3c/Download_on_the_App_Store_Badge.svg" alt="Download on App Store" height="80"></a>
  <a href="#"><img src="https://upload.wikimedia.org/wikipedia/commons/7/78/Google_Play_Store_badge_EN.svg" alt="Get it on Google Play" height="40"></a>
  
</div>

---

## ✨ Features

- 🏨 **Hotel Booking** - Search and book hotels worldwide with real-time availability
- 🛍️ **E-commerce** - Purchase digital products and services seamlessly
- 🔐 **User Authentication** - Secure login and registration with JWT
- 🌍 **Multi-language Support** - Including RTL support for Arabic
- 📱 **Cross-platform** - Works on both Android and iOS
- ⭐ **Loyalty Program** - Earn points and get rewards
- 💳 **Multiple Payment Options** - Stripe, PayPal, and more
- 🔔 **Real-time Notifications** - Stay updated with push notifications

## 🛠 Tech Stack

### Frontend
- **Framework**: Flutter 3.0.0+
- **State Management**: Provider/Riverpod
- **UI**: Material Design & Cupertino
- **Local Storage**: Hive/Shared Preferences
- **API Communication**: Dio/HTTP

### Backend
- **Framework**: Django REST Framework
- **Database**: PostgreSQL
- **Authentication**: JWT (Simple JWT)
- **Caching**: Redis
- **Task Queue**: Celery
- **Payment Integration**: Stripe, PayPal
- **Cloud Storage**: AWS S3

## 📊 Project Status

This project is currently in **active development** (v0.0.0). The backend structure is complete with 7 Django apps and 105+ Python files. Frontend development is in progress.

### Current Progress
- ✅ Backend architecture and structure
- ✅ Django apps setup (accounts, hotels, bookings, commerce, payments, loyalty, notifications)
- ✅ Core utilities and configurations
- ✅ Docker setup
- 🔄 API implementation (In Progress)
- 🔄 Flutter UI development (In Progress)
- ⏳ Testing and deployment (Planned)

## 📋 Prerequisites

- Flutter SDK 3.0.0+
- Python 3.9+
- PostgreSQL 14+
- Node.js 16+ (for development tools)
- Docker & Docker Compose (recommended)

## Getting Started

### Backend Setup

```bash
# Clone the repository
git clone https://github.com/tariqsaidofficial/travelify.git
cd travelify/backend

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`

# Install dependencies
pip install -r requirements/development.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your configuration

# Run migrations
python manage.py migrate

# Start the development server
python manage.py runserver
```

### Frontend Setup

```bash
# Navigate to frontend directory
cd ../frontend/travelify_app

# Install dependencies
flutter pub get

# Run the app
flutter run
```

## Documentation

For detailed technical documentation, architecture, and API references, please refer to the [Technical Documentation](/docs/travelify_technical_doc.md).

## Contributing

Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

Distributed under the MIT License. See `LICENSE` for more information.

## Contributors

### Core Development Team

<div align="center">

| Developer | Role | Contact | Links |
|-----------|------|---------|-------|
| **Alaa Sharbuka** | ![Full-Stack](https://img.shields.io/badge/Full--Stack-Developer-blue) | asharboky@gmail.com | - |
| **Rezaqi Adib** | ![Full-Stack](https://img.shields.io/badge/Full--Stack-Developer-blue) | rezakiadib@gmail.com | [GitHub](https://github.com/rezaqi) • [LinkedIn](https://www.linkedin.com/in/rezeqi) |
| **Gaith Khreiwesh** | ![Full-Stack](https://img.shields.io/badge/Full--Stack-Developer-blue) | khez90918@gmail.com | - |
| **Hasan Abu Wessam** | Developer | hsanmstf1984@gmail.com | - |
| **Tariq Said** | ![Full-Stack](https://img.shields.io/badge/Full--Stack-Developer-blue) | tariq.yousef@outlook.com | - |

</div>

**Project Repository**: [GitHub - Travelify](https://github.com/tariqsaidofficial/travelify)

## Acknowledgments

- [Choose an Open Source License](https://choosealicense.com)
- [GitHub Emoji cheat Sheet](https://www.webpagefx.com/tools/emoji-cheat-sheet)
- [Shields.io](https://shields.io/)
- [Best README Template](https://github.com/othneildrew/Best-README-Template)
