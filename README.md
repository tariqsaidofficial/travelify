![Travelify Logo](https://raw.githubusercontent.com/tariqsaidofficial/travelify/main/docs/logo.png)

# Travelify - Comprehensive Travel Platform

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Flutter](https://img.shields.io/badge/Flutter-3.0.0+-blue.svg?logo=flutter)](https://flutter.dev/)
[![Django](https://img.shields.io/badge/Django-4.2+-green.svg?logo=django)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg?logo=python)](https://www.python.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-14+-blue.svg?logo=postgresql)](https://www.postgresql.org/)

> An integrated mobile application that combines travel services (hotel booking), e-commerce, and digital services in one platform.

[View Demo](https://github.com/tariqsaidofficial/travelify#readme) | [Documentation](/docs/travelify_technical_doc.md) | [Report Bug](https://github.com/tariqsaidofficial/travelify/issues) | [Request Feature](https://github.com/tariqsaidofficial/travelify/issues/new)

## Features

- **Hotel Booking** - Search and book hotels worldwide
- **E-commerce** - Purchase digital products and services
- **User Authentication** - Secure login and registration
- **Multi-language Support** - Including RTL support for Arabic
- **Cross-platform** - Works on both Android and iOS

## Tech Stack

### Frontend
- **Framework**: Flutter 3.0.0+
- **State Management**: Provider/Riverpod
- **UI**: Material Design & Cupertino
- **Local Storage**: Hive/Shared Preferences

### Backend
- **Framework**: Django REST Framework
- **Database**: PostgreSQL
- **Authentication**: JWT
- **Caching**: Redis
- **Task Queue**: Celery

## Prerequisites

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

## Contact

- **Name**: Your Name
- **Twitter**: [@your_twitter](https://twitter.com/your_twitter)
- **Email**: email@example.com
- **Project Link**: [GitHub Repository](https://github.com/tariqsaidofficial/travelify)

## Acknowledgments

- [Choose an Open Source License](https://choosealicense.com)
- [GitHub Emoji cheat Sheet](https://www.webpagefx.com/tools/emoji-cheat-sheet)
- [Shields.io](https://shields.io/)
- [Best README Template](https://github.com/othneildrew/Best-README-Template)
