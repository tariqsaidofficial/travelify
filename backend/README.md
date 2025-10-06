# 🚀 Travelify Backend

هذا المجلد يحتوي على الكود المصدري للخادم الخلفي لتطبيق Travelify، مبني باستخدام Django REST Framework.

## 📁 الهيكل التنظيمي

```
backend/
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker Compose setup
├── travelify/            # Project settings
│   ├── __init__.py
│   ├── settings/
│   │   ├── base.py
│   │   ├── development.py
│   │   ├── production.py
│   │   └── testing.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── apps/                 # Django applications
│   ├── accounts/        # User management (17 files)
│   ├── hotels/          # Hotel management (10 files)
│   ├── bookings/        # Booking system (9 files)
│   ├── commerce/        # Digital products (8 files)
│   ├── payments/        # Payment processing (12 files)
│   │   └── services/    # Stripe & PayPal integration
│   ├── loyalty/         # Loyalty program (8 files)
│   └── notifications/   # Notification system (10 files)
├── core/                # Core utilities
│   ├── models.py
│   ├── permissions.py
│   ├── pagination.py
│   ├── exceptions.py
│   ├── validators.py
│   └── utils.py
├── scripts/             # Management scripts
│   ├── setup_db.py
│   ├── seed_data.py
│   └── backup.py
├── deployment/          # Deployment files
│   ├── nginx.conf
│   └── gunicorn.conf.py
├── media/               # User uploads
├── static/              # Static files
└── logs/                # Application logs
```

## 🚀 متطلبات التشغيل

- Python 3.9+
- PostgreSQL 14+
- Redis 6+
- Docker (اختياري للتطوير)

## 🛠️ الإعداد

1. إنشاء بيئة افتراضية:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # أو venv\Scripts\activate على Windows
   ```

2. تثبيت المتطلبات:
   ```bash
   pip install -r requirements/development.txt
   ```

3. إعداد ملف البيئة:
   ```bash
   cp .env.example .env
   # قم بتعديل ملف .env بالقيم المناسبة
   ```

4. تشغيل عمليات الهجرة:
   ```bash
   python manage.py migrate
   ```

5. تشغيل الخادم:
   ```bash
   python manage.py runserver
   ```

## 🧪 الاختبار

```bash
# تشغيل جميع الاختبارات
pytest

# تشغيل اختبارات تطبيق معين
pytest apps/accounts/tests/
```

## 📋 قائمة المهام (Todo List)

### 📂 تطبيقات النظام (apps/)
#### 🔹 الحسابات (accounts/)
- [ ] إنشاء نموذج المستخدم المخصص (Custom User Model)
- [ ] تنفيذ نظام المصادقة JWT
- [ ] إدارة الصلاحيات والأدوار
- [ ] واجهات API للمستخدمين

#### 🔹 الفنادق (hotels/)
- [ ] نموذج الفندق والغرف
- [ ] نظام البحث والتصفية
- [ ] إدارة التوافر والأسعار
- [ ] واجهات API للفنادق

#### 🔹 الحجوزات (bookings/)
- [ ] نموذج الحجز والدفع
- [ ] نظام تأكيد الحجز
- [ ] إشعارات الحجز
- [ ] واجهات API للحجوزات

#### 🔹 التجارة (commerce/)
- [ ] نموذج المنتجات الرقمية
- [ ] نظام التصنيفات
- [ ] سلة التسوق
- [ ] واجهات API للمنتجات

#### 🔹 المدفوعات (payments/)
- [ ] تكامل Stripe
- [ ] تكامل PayPal
- [ ] سجل المعاملات
- [ ] واجهات API للمدفوعات

#### 🔹 الولاء (loyalty/)
- [ ] نظام النقاط
- [ ] المكافآت والعروض
- [ ] سجل النقاط
- [ ] واجهات API للولاء

#### 🔹 الإشعارات (notifications/)
- [ ] نظام الإشعارات
- [ ] الإشعارات البريدية
- [ ] الإشعارات الفورية
- [ ] واجهات API للإشعارات

### 📂 المكونات الأساسية (core/)
#### 🔸 النماذج (models/)
- [ ] BaseModel مع الحقول المشتركة
- [ ] TimeStampedModel
- [ ] SoftDeleteModel

#### 🔸 الصلاحيات (permissions/)
- [ ] IsAdminUser
- [ ] IsHotelOwner
- [ ] IsBookingOwner

#### 🔸 الأدوات المساعدة (utils/)
- [ ] أدوات التحقق من الصحة
- [ ] معالجة الاستجابات
- [ ] معالجة الأخطاء

### ⚙️ الإعدادات (travelify/settings/)
- [ ] base.py - الإعدادات الأساسية
- [ ] development.py - إعدادات التطوير
- [ ] production.py - إعدادات الإنتاج
- [ ] testing.py - إعدادات الاختبار

### 📜 النصوص البرمجية (scripts/)
- [ ] setup_db.py - إعداد قاعدة البيانات
- [ ] seed_data.py - بيانات تجريبية
- [ ] backup.py - نسخ احتياطي

### 🚀 النشر (deployment/)
- [ ] Dockerfile
- [ ] docker-compose.yml
- [ ] nginx.conf
- [ ] gunicorn.conf.py

## 🤝 المساهمة

1. قم بعمل Fork للمشروع
2. أنشئ فرعاً جديداً: `git checkout -b feature/اسم-الميزة`
3. قم بالتعديلات المطلوبة
4. أرسل Pull Request

## 📄 الترخيص

هذا المشروع مرخص تحت [MIT License](LICENSE).

---

تم التطوير بواسطة فريق Travelify © 2025