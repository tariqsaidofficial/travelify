# 🎯 دليل فريق Backend - Travelify

## 📋 نظرة عامة

مرحباً بكم في فريق Backend لمشروع **Travelify**! هذا الدليل سيساعدكم على فهم البنية التنظيمية والبدء في التطوير بشكل فعال.

---

## 🔧 المعلومات التقنية

### 📦 التكنولوجيا المستخدمة

**اللغة البرمجية:**
- Python 3.10+

**Framework:**
- Django 4.2.25
- Django REST Framework 3.15.2

**قاعدة البيانات:**
- PostgreSQL (Production)
- SQLite (Development/Testing)

**المصادقة:**
- JWT (JSON Web Tokens) - djangorestframework-simplejwt 5.5.1

**المكتبات الرئيسية:**
- `django-cors-headers` - للتعامل مع CORS
- `drf-spectacular` - توثيق API تلقائي
- `django-environ` - إدارة Environment Variables
- `celery` - المهام غير المتزامنة
- `redis` - Caching
- `stripe` & `paypalrestsdk` - معالجة المدفوعات
- `boto3` & `django-storages` - تخزين الملفات (AWS S3)
- `sentry-sdk` - مراقبة الأخطاء

### 📂 هيكل المشروع

```
backend/
├── apps/                    # تطبيقات Django
│   ├── accounts/           # المستخدمين والمصادقة
│   ├── hotels/             # إدارة الفنادق
│   ├── bookings/           # نظام الحجوزات
│   ├── commerce/           # المنتجات الرقمية
│   ├── payments/           # معالجة المدفوعات
│   ├── loyalty/            # برنامج الولاء
│   └── notifications/      # نظام الإشعارات
├── core/                   # المكونات المشتركة
├── travelify/              # إعدادات المشروع
│   └── settings/
│       ├── base.py        # الإعدادات الأساسية
│       ├── development.py # إعدادات التطوير
│       └── production.py  # إعدادات الإنتاج
├── scripts/                # نصوص مساعدة
├── requirements/           # متطلبات المشروع
└── manage.py              # أداة إدارة Django
```

### 🌐 المستودع على GitHub

**Repository:** https://github.com/tariqsaidofficial/travelify

**البرانش الرئيسي للتطوير:**
- `dev` - https://github.com/tariqsaidofficial/travelify/tree/dev

**مجلد Backend:**
- https://github.com/tariqsaidofficial/travelify/tree/dev/backend

**⚠️ مهم جداً:**
- ✅ **التزم بالهيكل التنظيمي الحالي** - لا تغير أسماء المجلدات أو البنية
- ✅ **اعمل على برانش `dev` فقط**
- ✅ **لا تعمل Push مباشر** - استخدم Pull Requests فقط

---

## 🏗️ البنية المعمارية

### نظام الربط
```
Flutter Mobile App (Frontend)
        ↓
    HTTPS REST API
    JWT Authentication
        ↓
Django REST Framework (Backend)
        ↓
PostgreSQL Database
```

**⚠️ مهم:** التطبيق يعمل بنظام **API-Based Architecture** - الفصل التام بين Frontend و Backend.

---

## 📁 الهيكل التنظيمي (لا تغيره!)

**⚠️ تحذير:** الهيكل التالي محدد ومعتمد - **لا تقم بتغيير أسماء المجلدات أو البنية**

```
backend/
├── apps/                      # تطبيقات Django
│   ├── accounts/             # المستخدمين والمصادقة
│   ├── hotels/               # إدارة الفنادق
│   ├── bookings/             # نظام الحجوزات
│   ├── commerce/             # المنتجات الرقمية
│   ├── payments/             # معالجة المدفوعات
│   ├── loyalty/              # برنامج الولاء
│   └── notifications/        # نظام الإشعارات
├── core/                     # المكونات المشتركة
├── travelify/                # إعدادات المشروع
│   └── settings/
│       ├── base.py          # الإعدادات الأساسية
│       ├── development.py   # للتطوير المحلي
│       └── production.py    # للإنتاج
├── scripts/                  # نصوص مساعدة
├── requirements.txt          # المتطلبات الأساسية
├── manage.py                # أداة إدارة Django
└── .env                     # المتغيرات البيئية (لا ترفعه لـ Git!)
```

---

## 🚀 البدء السريع

### 1️⃣ استنساخ المشروع

```bash
# استنساخ المستودع
git clone https://github.com/tariqsaidofficial/travelify.git
cd travelify

# التبديل إلى برانش dev
git checkout dev

# الانتقال إلى مجلد Backend
cd backend
```

### 2️⃣ الإعداد الأولي

```bash
# إنشاء البيئة الافتراضية
python -m venv venv
source venv/bin/activate  # Mac/Linux
# venv\Scripts\activate   # Windows

# تثبيت المتطلبات
pip install -r requirements.txt

# إعداد ملف البيئة
cp .env.example .env
# عدل الملف بالقيم المناسبة (اطلب من المسؤول)

# إعداد قاعدة البيانات
python manage.py migrate

# إنشاء مستخدم إداري (للتطوير المحلي)
python manage.py createsuperuser

# تشغيل الخادم المحلي
python manage.py runserver
```

### 3️⃣ التحقق من التشغيل

```bash
# API: http://127.0.0.1:8000/api/
# Admin: http://127.0.0.1:8000/admin/
# Docs: http://127.0.0.1:8000/api/docs/
```

### 4️⃣ إنشاء Branch جديد للعمل

```bash
# أنشئ branch جديد من dev
git checkout -b feature/your-feature-name

# مثال:
git checkout -b feature/add-hotel-reviews
git checkout -b fix/booking-validation
```

---

## 🔌 واجهات API الرئيسية

### Authentication
```
POST   /api/auth/register/
POST   /api/auth/login/
POST   /api/auth/logout/
GET    /api/auth/profile/
```

### Hotels
```
GET    /api/hotels/
GET    /api/hotels/{id}/
POST   /api/hotels/
GET    /api/hotels/search/
```

### Bookings
```
POST   /api/bookings/
GET    /api/bookings/
GET    /api/bookings/{id}/
PUT    /api/bookings/{id}/cancel/
```

### Commerce
```
GET    /api/products/
POST   /api/orders/
```

### Payments
```
POST   /api/payments/create/
POST   /api/payments/confirm/
```

---

## 📝 معايير التطوير

### نموذج Model
```python
from django.db import models
from core.models import TimeStampedModel

class Hotel(TimeStampedModel):
    name = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    rating_avg = models.DecimalField(max_digits=3, decimal_places=2)
    
    class Meta:
        db_table = 'hotels'
        ordering = ['-created_at']
```

### Serializer
```python
from rest_framework import serializers

class HotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = ['id', 'name', 'city', 'rating_avg']
```

### View
```python
from rest_framework import viewsets

class HotelViewSet(viewsets.ModelViewSet):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer
```

---

## 🔄 التكامل مع Frontend

### ⚠️ قواعد مهمة جداً - اقرأها بعناية!

#### 🚫 ممنوع منعاً باتاً:
1. **تغيير مسارات API** بدون إخطار Frontend (سيكسر التطبيق)
2. **تغيير أسماء الحقول في JSON** (مثل: `name` → `hotel_name`)
3. **حذف حقول من Response** حتى لو تبدو غير مستخدمة
4. **تغيير نوع البيانات** (مثل: String → Integer)
5. **تغيير HTTP Status Codes** المتفق عليها

#### ✅ مطلوب دائماً:
1. **استخدام نظام الاستجابة الموحد** (انظر أدناه)
2. **التوثيق الفوري** لأي تغيير في Swagger
3. **إخطار Frontend** قبل 48 ساعة من أي تغيير
4. **API Versioning** عند التغييرات الكبيرة
5. **Backward Compatibility** للنسخ القديمة

### 📋 نظام الاستجابة الموحد (Mandatory)

**✅ استجابة ناجحة:**
```json
{
    "success": true,
    "data": {
        "id": 1,
        "name": "فندق الريتز",
        "city": "القاهرة"
    },
    "message": "تمت العملية بنجاح",
    "metadata": {
        "timestamp": "2025-10-27T08:40:02Z",
        "version": "1.0.0",
        "request_id": "uuid-here"
    }
}
```

**❌ استجابة خطأ:**
```json
{
    "success": false,
    "error": {
        "code": "VALIDATION_ERROR",
        "message": "البيانات المدخلة غير صحيحة",
        "details": "اسم الفندق يجب أن يكون 3 أحرف على الأقل",
        "field_errors": {
            "name": ["هذا الحقل مطلوب"],
            "city": ["المدينة غير صحيحة"]
        }
    },
    "metadata": {
        "timestamp": "2025-10-27T08:40:02Z",
        "request_id": "uuid-here"
    }
}
```

**📄 استجابة مع Pagination:**
```json
{
    "success": true,
    "data": {
        "results": [...],
        "pagination": {
            "count": 100,
            "page": 1,
            "page_size": 20,
            "total_pages": 5,
            "next": "http://api.../hotels?page=2",
            "previous": null
        }
    }
}
```

---

## 🛡️ معالجة الأخطاء الشاملة (Error Handling)

### 1️⃣ إنشاء Custom Exception Handler

```python
# core/exceptions.py

from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
import logging
import uuid
from datetime import datetime

logger = logging.getLogger(__name__)

def custom_exception_handler(exc, context):
    """معالج أخطاء مخصص لجميع الاستثناءات"""
    
    # الحصول على الاستجابة الافتراضية من DRF
    response = exception_handler(exc, context)
    
    # إنشاء request_id فريد لتتبع الخطأ
    request_id = str(uuid.uuid4())
    
    # تسجيل الخطأ في Logs
    logger.error(
        f"Request ID: {request_id} | Error: {str(exc)} | "
        f"Path: {context['request'].path}"
    )
    
    # إذا كان DRF تعامل مع الخطأ
    if response is not None:
        custom_response = {
            'success': False,
            'error': {
                'code': get_error_code(exc),
                'message': get_user_friendly_message(exc),
                'details': str(exc),
                'field_errors': response.data if isinstance(response.data, dict) else {}
            },
            'metadata': {
                'timestamp': datetime.utcnow().isoformat() + 'Z',
                'request_id': request_id,
                'path': context['request'].path
            }
        }
        response.data = custom_response
    else:
        # أخطاء غير متوقعة (500)
        custom_response = {
            'success': False,
            'error': {
                'code': 'INTERNAL_SERVER_ERROR',
                'message': 'حدث خطأ داخلي في الخادم',
                'details': str(exc) if settings.DEBUG else 'خطأ غير متوقع',
                'request_id': request_id
            },
            'metadata': {
                'timestamp': datetime.utcnow().isoformat() + 'Z',
                'request_id': request_id
            }
        }
        response = Response(
            custom_response,
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
    
    return response

def get_error_code(exc):
    """تحديد كود الخطأ بناءً على نوع الاستثناء"""
    error_codes = {
        'ValidationError': 'VALIDATION_ERROR',
        'NotAuthenticated': 'AUTHENTICATION_REQUIRED',
        'PermissionDenied': 'PERMISSION_DENIED',
        'NotFound': 'NOT_FOUND',
        'MethodNotAllowed': 'METHOD_NOT_ALLOWED',
        'Throttled': 'RATE_LIMIT_EXCEEDED',
    }
    return error_codes.get(exc.__class__.__name__, 'UNKNOWN_ERROR')

def get_user_friendly_message(exc):
    """رسائل واضحة للمستخدم"""
    messages = {
        'NotAuthenticated': 'يجب تسجيل الدخول أولاً',
        'PermissionDenied': 'ليس لديك صلاحية للقيام بهذا الإجراء',
        'NotFound': 'العنصر المطلوب غير موجود',
        'ValidationError': 'البيانات المدخلة غير صحيحة',
        'Throttled': 'تم تجاوز الحد المسموح من الطلبات، حاول لاحقاً',
    }
    return messages.get(exc.__class__.__name__, str(exc))
```

### 2️⃣ Custom Exceptions

```python
# core/exceptions.py (تابع)

from rest_framework.exceptions import APIException

class BookingNotAvailableException(APIException):
    status_code = 400
    default_detail = 'الغرفة غير متاحة في هذا التاريخ'
    default_code = 'BOOKING_NOT_AVAILABLE'

class PaymentFailedException(APIException):
    status_code = 402
    default_detail = 'فشلت عملية الدفع'
    default_code = 'PAYMENT_FAILED'

class InsufficientLoyaltyPointsException(APIException):
    status_code = 400
    default_detail = 'نقاط الولاء غير كافية'
    default_code = 'INSUFFICIENT_POINTS'
```

### 3️⃣ استخدام معالجة الأخطاء في Views

```python
# apps/bookings/views.py

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from core.exceptions import BookingNotAvailableException
import logging

logger = logging.getLogger(__name__)

class BookingViewSet(viewsets.ModelViewSet):
    
    def create(self, request):
        """إنشاء حجز جديد مع معالجة شاملة للأخطاء"""
        try:
            # التحقق من صحة البيانات
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            
            # التحقق من التوفر
            if not self._check_availability(serializer.validated_data):
                raise BookingNotAvailableException()
            
            # حفظ الحجز
            booking = serializer.save(user=request.user)
            
            # إرسال إشعار
            try:
                self._send_booking_notification(booking)
            except Exception as e:
                # لا تفشل العملية إذا فشل الإشعار
                logger.warning(f"فشل إرسال الإشعار: {str(e)}")
            
            return Response({
                'success': True,
                'data': serializer.data,
                'message': 'تم إنشاء الحجز بنجاح'
            }, status=status.HTTP_201_CREATED)
            
        except BookingNotAvailableException:
            raise  # سيتم معالجته بواسطة custom_exception_handler
        except Exception as e:
            logger.error(f"خطأ في إنشاء الحجز: {str(e)}")
            raise
    
    def _check_availability(self, data):
        """التحقق من توفر الغرفة"""
        # منطق التحقق
        return True
```

### 4️⃣ Validation Errors

```python
# apps/hotels/serializers.py

from rest_framework import serializers
from .models import Hotel

class HotelSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Hotel
        fields = '__all__'
    
    def validate_name(self, value):
        """التحقق من اسم الفندق"""
        if len(value) < 3:
            raise serializers.ValidationError(
                "اسم الفندق يجب أن يكون 3 أحرف على الأقل"
            )
        if Hotel.objects.filter(name=value).exists():
            raise serializers.ValidationError(
                "يوجد فندق بنفس الاسم بالفعل"
            )
        return value
    
    def validate(self, data):
        """التحقق من البيانات الكاملة"""
        if data.get('check_in_time') >= data.get('check_out_time'):
            raise serializers.ValidationError({
                'check_out_time': 'وقت المغادرة يجب أن يكون بعد وقت الوصول'
            })
        return data
```

### 5️⃣ HTTP Status Codes المستخدمة

| الكود | المعنى | متى يستخدم |
|------|--------|------------|
| 200 | OK | عملية ناجحة (GET, PUT, PATCH) |
| 201 | Created | تم إنشاء مورد جديد (POST) |
| 204 | No Content | حذف ناجح (DELETE) |
| 400 | Bad Request | بيانات غير صحيحة |
| 401 | Unauthorized | غير مصرح (Token مفقود/خاطئ) |
| 403 | Forbidden | ممنوع (لا توجد صلاحية) |
| 404 | Not Found | المورد غير موجود |
| 405 | Method Not Allowed | HTTP Method غير مسموح |
| 429 | Too Many Requests | تجاوز الحد المسموح |
| 500 | Internal Server Error | خطأ في الخادم |
| 503 | Service Unavailable | الخدمة غير متاحة مؤقتاً |

---

## ⚠️ التنبيهات والمخاطر الحرجة

### 🔴 مخاطر عالية (Critical)

#### 1. تغيير API بدون تنسيق
**المخاطرة:** كسر كامل للتطبيق
```python
# ❌ خطر كارثي - لا تفعل هذا أبداً
class HotelViewSet(viewsets.ModelViewSet):
    # تغيير المسار من /api/hotels/ إلى /api/hotel-list/
    # سيكسر جميع طلبات Frontend!
```

**الحل:**
```python
# ✅ استخدم API Versioning
# urls.py
urlpatterns = [
    path('api/v1/hotels/', HotelViewSetV1.as_view()),  # النسخة القديمة
    path('api/v2/hotels/', HotelViewSetV2.as_view()),  # النسخة الجديدة
]
```

#### 2. عدم معالجة الأخطاء
**المخاطرة:** تسريب معلومات حساسة، تجربة مستخدم سيئة
```python
# ❌ خطر أمني
def my_view(request):
    user = User.objects.get(id=request.data['user_id'])  # قد يفشل!
    # إذا فشل، سيظهر Stack Trace كامل للمستخدم
```

**الحل:**
```python
# ✅ معالجة صحيحة
def my_view(request):
    try:
        user = User.objects.get(id=request.data.get('user_id'))
    except User.DoesNotExist:
        raise NotFound('المستخدم غير موجود')
    except KeyError:
        raise ValidationError('user_id مطلوب')
```

#### 3. تخزين Secrets في الكود
**المخاطرة:** اختراق أمني
```python
# ❌ خطر أمني كارثي
STRIPE_SECRET_KEY = 'sk_live_xxxxxxxxxxxxx'  # في الكود!
```

**الحل:**
```python
# ✅ استخدم Environment Variables
import environ
env = environ.Env()
STRIPE_SECRET_KEY = env('STRIPE_SECRET_KEY')  # من .env
```

### 🟡 مخاطر متوسطة (Medium)

#### 4. عدم استخدام Transactions
**المخاطرة:** بيانات غير متسقة
```python
# ❌ خطر: إذا فشلت الدفعة، الحجز سيبقى!
def create_booking(request):
    booking = Booking.objects.create(...)  # نجح
    payment = process_payment(...)  # فشل!
    # الآن لدينا حجز بدون دفع!
```

**الحل:**
```python
# ✅ استخدم Database Transactions
from django.db import transaction

@transaction.atomic
def create_booking(request):
    booking = Booking.objects.create(...)
    payment = process_payment(...)
    # إذا فشل أي شيء، سيتم التراجع عن كل شيء
```

#### 5. N+1 Query Problem
**المخاطرة:** أداء بطيء جداً
```python
# ❌ سيء للأداء
hotels = Hotel.objects.all()
for hotel in hotels:
    print(hotel.owner.name)  # استعلام جديد لكل فندق!
```

**الحل:**
```python
# ✅ استخدم select_related
hotels = Hotel.objects.select_related('owner').all()
for hotel in hotels:
    print(hotel.owner.name)  # استعلام واحد فقط!
```

### 🟢 أفضل الممارسات (Best Practices)

#### 6. استخدام Logging بشكل صحيح
```python
import logging

logger = logging.getLogger(__name__)

def my_view(request):
    logger.info(f"User {request.user.id} accessed hotels list")
    try:
        # عملية
        logger.debug("Processing hotel data...")
    except Exception as e:
        logger.error(f"Error: {str(e)}", exc_info=True)
        raise
```

#### 7. Rate Limiting
```python
# settings/base.py
REST_FRAMEWORK = {
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle'
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '100/hour',  # للزوار
        'user': '1000/hour',  # للمستخدمين
    }
}
```

---

## 🧪 الاختبارات

```bash
# جميع الاختبارات
pytest

# تطبيق معين
pytest apps/hotels/tests/

# مع تقرير التغطية
pytest --cov=apps
```

---

## 🔒 الأمان

### JWT Authentication
```python
# Frontend يرسل Token في Header:
Authorization: Bearer <token>

# Backend يتحقق تلقائياً
```

### الصلاحيات
```python
from rest_framework.permissions import IsAuthenticated

class MyView(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
```

---

## 📊 قاعدة البيانات

```bash
# إنشاء هجرات
python manage.py makemigrations

# تطبيق الهجرات
python manage.py migrate

# بيانات تجريبية
python scripts/seed_data.py
```

---

## 🔄 سير العمل (Git Workflow)

### 📝 قواعد العمل الأساسية

**⚠️ مهم جداً:**
1. ✅ **لا تعمل Push مباشر إلى `dev` أو `main`**
2. ✅ **استخدم Pull Requests فقط**
3. ✅ **كل feature/fix في branch منفصل**
4. ✅ **اطلب Code Review قبل الدمج**

### 🔀 خطوات العمل

#### 1️⃣ بدء العمل على Feature جديد

```bash
# تحديث برانش dev
git checkout dev
git pull origin dev

# إنشاء branch جديد
git checkout -b feature/your-feature-name

# مثال:
git checkout -b feature/add-hotel-search
git checkout -b fix/payment-error
```

#### 2️⃣ أثناء العمل

```bash
# إضافة التغييرات
git add .

# عمل Commit مع رسالة واضحة
git commit -m "feat: add hotel search functionality"
git commit -m "fix: resolve payment validation error"

# رفع التغييرات لـ GitHub
git push origin feature/your-feature-name
```

#### 3️⃣ إنشاء Pull Request

1. اذهب إلى: https://github.com/tariqsaidofficial/travelify/pulls
2. اضغط **New Pull Request**
3. اختر:
   - **Base:** `dev`
   - **Compare:** `feature/your-feature-name`
4. اكتب وصف واضح للتغييرات
5. اطلب Review من المسؤولين
6. انتظر الموافقة والدمج

**⚠️ لا تقم بالدمج بنفسك!** - سيتم المراجعة والدمج من قبل المسؤولين (Stage 1)

### 📋 معايير Commit Messages

```bash
# استخدم البادئات التالية:
feat: إضافة ميزة جديدة
fix: إصلاح خطأ
refactor: إعادة هيكلة الكود
docs: تحديث التوثيق
test: إضافة اختبارات
style: تنسيق الكود
chore: مهام صيانة

# أمثلة:
git commit -m "feat: add hotel rating system"
git commit -m "fix: resolve booking date validation"
git commit -m "refactor: optimize database queries"
```

---

## 🚨 الأخطاء الشائعة

### خطأ قاعدة البيانات
```bash
# تحقق من .env
DB_NAME=travelify_db
DB_USER=travelify_user
DB_PASSWORD=your_password
```

### خطأ CORS
```python
# settings/base.py
CORS_ALLOW_ALL_ORIGINS = True  # للتطوير
```

---

## 📚 الموارد

- [Django Docs](https://docs.djangoproject.com/)
- [DRF Docs](https://www.django-rest-framework.org/)
- [PostgreSQL Docs](https://www.postgresql.org/docs/)

---

## ✅ Checklist شامل قبل Push

### 🔍 قبل كتابة الكود
```
☐ قراءة المتطلبات بعناية
☐ التأكد من فهم API Contract
☐ مراجعة الوثائق الفنية
☐ التنسيق مع Frontend إذا لزم الأمر
```

### 💻 أثناء كتابة الكود
```
☐ اتباع معايير PEP8
☐ كتابة Docstrings للدوال
☐ معالجة جميع الأخطاء المحتملة
☐ استخدام Type Hints
☐ تجنب Hard-coded Values
☐ استخدام Environment Variables للـ Secrets
```

### 🧪 قبل الـ Commit
```
☐ تشغيل جميع الاختبارات: pytest
☐ التحقق من Code Coverage: pytest --cov
☐ فحص PEP8: flake8
☐ فحص الأمان: bandit -r apps/
☐ التحقق من Migrations: python manage.py makemigrations --check
☐ اختبار API بـ Postman/Thunder Client
```

### 📝 قبل إنشاء Pull Request
```
☐ كتابة Commit Messages واضحة
☐ تحديث API Documentation (Swagger) إذا لزم
☐ مراجعة الكود (Self Code Review)
☐ التأكد من عدم وجود print() statements
☐ التأكد من عدم وجود TODO غير محلولة
☐ حذف الكود المعلق (Commented Code)
☐ التأكد من تحديث .env.example إذا أضفت متغيرات جديدة
☐ التأكد من عدم رفع .env أو أي ملفات حساسة
```

### 🔄 بعد Push وإنشاء PR
```
☐ كتابة وصف واضح للـ Pull Request
☐ إضافة Screenshots إذا كان هناك تغييرات UI
☐ ربط PR بـ Issue المتعلق (إن وجد)
☐ طلب Code Review من المسؤولين
☐ الرد على ملاحظات المراجعين
☐ إخطار فريق Frontend إذا كان هناك تغييرات في API
```

### ⚠️ تنبيهات خاصة - اقرأها بعناية!
```
☐ إذا غيرت API Endpoints: أخبر Frontend فوراً قبل الدمج
☐ إذا غيرت Database Schema: راجع مع الفريق أولاً
☐ إذا أضفت Dependency جديدة: أضفها في requirements.txt
☐ إذا غيرت Environment Variables: حدّث .env.example
☐ لا تدمج PR بنفسك - انتظر موافقة المسؤولين
☐ لا تعمل Push مباشر على dev أو main
```

---

## 🤝 التواصل والتنسيق

### مع فريق Frontend
- **قبل تغيير API Endpoints**: أخبرهم قبل 48 ساعة على الأقل
- **عند إضافة endpoint جديد**: وثقه في Swagger فوراً
- **عند تغيير بنية JSON**: نسق معهم أولاً
- **عند تغيير HTTP Status Codes**: أخطرهم

### مع فريق Backend
- **قبل تغيير Database Schema**: ناقش مع الفريق
- **عند إضافة Model جديد**: اتبع نفس النمط الموجود
- **عند مشكلة تقنية**: اسأل في قناة الفريق

### مع المسؤولين (Stage 1)
- **عند الانتهاء من Feature**: أنشئ Pull Request
- **عند الحاجة لـ Environment Variables**: اطلب القيم الصحيحة
- **عند مشكلة في الـ Deployment**: أبلغهم فوراً

### 📢 قنوات التواصل
- **GitHub Issues**: للمشاكل والـ Bugs
- **Pull Requests**: للمراجعة والنقاش
- **قناة الفريق**: للتنسيق اليومي

---

**تم إعداده بواسطة فريق Travelify © 2025**
