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
