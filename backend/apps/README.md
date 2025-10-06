# تطبيقات النظام

هذا المجلد يحتوي على تطبيقات Django المنفصلة التي تشكل نظام Travelify.

## قائمة التطبيقات

1. **accounts**: إدارة المستخدمين والمصادقة
2. **hotels**: إدارة الفنادق والغرف
3. **bookings**: إدارة الحجوزات
4. **commerce**: إدارة المنتجات الرقمية
5. **payments**: معالجة المدفوعات
6. **loyalty**: نظام نقاط الولاء
7. **notifications**: نظام الإشعارات

## هيكل كل تطبيق

كل تطبيق يجب أن يتبع الهيكل التالي:

```
app_name/
├── __init__.py
├── admin.py          # إعدادات لوحة الإدارة
├── apps.py           # إعدادات التطبيق
├── models.py         # نماذج البيانات
├── serializers.py    # محولات API
├── views.py          # واجهات API
├── urls.py           # مسارات API
├── permissions.py    # أذونات الوصول
├── services.py       # منطق الأعمال
├── tasks.py          # مهام الخلفية (إذا لزم الأمر)
├── tests/            # اختبارات الوحدة
│   ├── __init__.py
│   ├── test_models.py
│   ├── test_views.py
│   └── test_services.py
└── utils/            # أدوات مساعدة
    └── __init__.py
```
