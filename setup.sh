#!/bin/bash

# إنشاء الهيكل الأساسي
mkdir -p Travelify/{.github/workflows,backend,frontend,docs,scripts}

# هيكل الخادم الخلفي (Django)
mkdir -p Travelify/backend/travelify_backend/{.vscode,apps,core,config,static,media,logs,scripts}
mkdir -p Travelify/backend/requirements

# هيكل الواجهة الأمامية (Flutter)
mkdir -p Travelify/frontend/travelify_app/{lib,test,integration_test,assets/{images,icons,fonts}}
mkdir -p Travelify/frontend/travelify_app/lib/{core,data,domain,presentation}
mkdir -p Travelify/frontend/travelify_app/lib/core/{constants,errors,network,routes,utils}
mkdir -p Travelify/frontend/travelify_app/lib/data/{models,repositories,services}
mkdir -p Travelify/frontend/travelify_app/lib/domain/{entities,repositories,usecases}
mkdir -p Travelify/frontend/travelify_app/lib/presentation/{screens,widgets,providers}

# إنشاء ملفات أساسية
touch Travelify/backend/requirements/{base.txt,development.txt,production.txt}
touch Travelify/backend/travelify_backend/.env.example
touch Travelify/backend/travelify_backend/.gitignore
touch Travelify/backend/travelify_backend/README.md
touch Travelify/frontend/travelify_app/pubspec.yaml
touch Travelify/frontend/travelify_app/README.md
touch Travelify/README.md

# إنشاء ملف .gitignore شامل
cat > Travelify/.gitignore << 'EOL'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Django
*.log
local_settings.py
db.sqlite3
db.sqlite3-journal
media/

# Flutter
.flutter-plugins
.flutter-plugins-dependencies
.packages
.pub-cache/
.pub/
/build/
.idea
.vscode
*.iml
*.log
*.json
*.lock
.dart_tool/
.flutter/
.ios/
android/
ios/
web/
windows/
macos/
linux/

# Environment variables
.env
.env.*
!.env.example

# OS generated files
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db
EOL

# إنشاء ملف README.md للمشروع
cat > Travelify/README.md << 'EOL'
# Travelify - منصة السفر الشاملة

## نظرة عامة
Travelify هو تطبيق متكامل يجمع بين خدمات السفر (حجز الفنادق) والتجارة الإلكترونية والخدمات الرقمية في منصة واحدة.

## هيكل المشروع
- `backend/`: يحتوي على كود الخادم الخلفي (Django)
- `frontend/`: يحتوي على كود تطبيق الجوال (Flutter)
- `docs/`: الوثائق التقنية
- `scripts/`: نصوص مساعدة

## متطلبات النظام
- Docker و Docker Compose (مستحسن)
- Python 3.9+
- Flutter 3.0.0+
- Node.js 16+ (لأدوات التطوير)

## الإعداد والتشغيل
### الخادم الخلفي
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
# أو venv\Scripts\activate على Windows
pip install -r requirements/development.txt
python manage.py migrate
python manage.py runserver