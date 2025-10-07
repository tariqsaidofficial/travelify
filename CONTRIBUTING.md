# إرشادات المساهمة في مشروع Travelify

شكراً لاهتمامك بالمساهمة في مشروع Travelify! هذه الوثيقة توضح كيفية المساهمة في المشروع.

## المطورون والمساهمون

### الفريق الأساسي

- **Alaa Sharbuka** ![Full-Stack](https://img.shields.io/badge/Full--Stack-Developer-blue)  
  📧 asharboky@gmail.com

- **Rezaqi Adib** ![Full-Stack](https://img.shields.io/badge/Full--Stack-Developer-blue)  
  📧 rezakiadib@gmail.com  
  🔗 [GitHub](https://github.com/rezaqi) | [LinkedIn](https://www.linkedin.com/in/rezeqi)

- **Gaith Khreiwesh** ![Full-Stack](https://img.shields.io/badge/Full--Stack-Developer-blue)  
  📧 khez90918@gmail.com

- **Hasan Abu Wessam**  
  📧 hsanmstf1984@gmail.com

- **Tariq Said** ![Full-Stack](https://img.shields.io/badge/Full--Stack-Developer-blue)  
  📧 tariq.yousef@outlook.com

## المبادئ التوجيهية

### 1. الإبلاغ عن الأخطاء
- تحقق أولاً من عدم وجود تقرير سابق عن المشكلة
- استخدم القالب المخصص للإبلاغ عن الأخطاء
- أرفق رسائل الخطأ والخطوات اللازمة لإعادة إنتاج المشكلة

### 2. تطوير ميزات جديدة
1. أنشئ فرعاً جديداً من `develop`
2. اتبع دليل أنماط البرمجة
3. أضف اختبارات لوظائفك
4. قم بتحديث الوثائق
5. أرسل طلب سحب (Pull Request)

### 3. دليل أنماط البرمجة
- استخدم Black لتنسيق الكود
- التزم بـ PEP 8
- اكتب تعليقات توضيحية للوظائف المعقدة
- استخدم أسماء متغيرات واضحة وموحدة

### 4. دليل الالتزام

```bash
# إنشاء فرع جديد
$ git checkout -b feature/اسم-الميزة

# إضافة التغييرات
$ git add .

# عمل commit
$ git commit -m "نوع: وصف موجز للتغييرات"

# دفع التغييرات
$ git push origin feature/اسم-الميزة
```

### 5. أنواع الـ Commits
- `feat`: إضافة ميزة جديدة
- `fix`: إصلاح خطأ
- `docs`: تحديثات الوثائق
- `style`: تنسيق الكود
- `refactor`: إعادة هيكلة الكود
- `test`: إضافة أو تحديث الاختبارات
- `chore`: مهام صيانة

### 6. الاختبارات
- تأكد من نجاح جميع الاختبارات الحالية
- أضف اختبارات لكل ميزة جديدة
- استخدم Pytest لتنفيذ الاختبارات

### 7. التوثيق
- قم بتحديث ملفات README.md ذات الصلة
- أضف تعليقات توثيقية للوظائف الجديدة
- قم بتحديث قائمة المهام المكتملة

### 8. إرسال طلب السحب (Pull Request)
- تأكد من أن الكود يتبع إرشادات المشروع
- أضف وصفاً واضحاً للتغييرات
- حدد المشكلة التي يتم حلها (إذا وجدت)

## شكراً لك على مساهمتك!
