# 🎯 دليل فريق Frontend - Travelify

## 📋 نظرة عامة

مرحباً بكم في فريق Frontend لمشروع **Travelify**! هذا الدليل سيساعدكم على فهم البنية التنظيمية والبدء في التطوير بشكل فعال.

---

## 🔧 المعلومات التقنية

### 📱 التكنولوجيا المستخدمة

**Framework:**
- Flutter 3.0.0+
- Dart 3.0.0+

**State Management:**
- Provider 6.0.5
- Flutter Riverpod 2.4.0

**Navigation:**
- Go Router 12.0.0

**Network & API:**
- Dio 5.3.2 (HTTP Client)
- Retrofit 4.0.3 (Type-safe API calls)
- Pretty Dio Logger 1.3.1

**Storage:**
- Flutter Secure Storage 9.0.0 (للـ Tokens)
- Shared Preferences 2.2.2
- Hive 2.2.3 (Local Database)
- SQLite 2.3.0

**UI Components:**
- Cached Network Image 3.3.0
- Shimmer 3.0.0
- Lottie 2.6.0
- Carousel Slider 4.2.1

**Maps & Location:**
- Google Maps Flutter 2.5.0
- Geolocator 10.1.0

**Payment:**
- Flutter Stripe 9.5.0

**Analytics & Monitoring:**
- Firebase Core 2.22.0
- Firebase Analytics 10.6.0
- Firebase Crashlytics 3.4.0
- Sentry Flutter 7.13.0

### 🌐 المستودع على GitHub

**Repository:** https://github.com/tariqsaidofficial/travelify

**البرانش الرئيسي للتطوير:**
- `dev` - https://github.com/tariqsaidofficial/travelify/tree/dev

**مجلد Frontend:**
- https://github.com/tariqsaidofficial/travelify/tree/dev/frontend/travelify_app

**⚠️ مهم جداً:**
- ✅ **التزم بالهيكل التنظيمي الحالي** - لا تغير أسماء المجلدات أو البنية
- ✅ **اعمل على برانش `dev` فقط**
- ✅ **لا تعمل Push مباشر** - استخدم Pull Requests فقط

---

## 🏗️ البنية المعمارية

### نظام الربط
```
Flutter Mobile App (Frontend)
    ├── Android
    └── iOS
        ↓
    HTTP Client (Dio)
    JWT Token Management
        ↓
    REST API (Backend)
        ↓
    Django Backend
```

**⚠️ مهم:** التطبيق يعمل بنظام **API-Based Architecture** - التواصل مع Backend عبر REST API فقط.

---

## 📁 الهيكل التنظيمي

```
lib/
├── main.dart                 # نقطة البداية
├── app.dart                  # إعدادات التطبيق
├── core/                     # المكونات الأساسية
│   ├── constants/           # الثوابت
│   │   ├── api_endpoints.dart
│   │   ├── app_colors.dart
│   │   └── app_strings.dart
│   ├── network/             # طبقة الشبكة
│   │   ├── api_client.dart
│   │   └── network_info.dart
│   ├── routes/              # التنقل
│   │   └── app_router.dart
│   └── utils/               # أدوات مساعدة
│       └── validators.dart
├── data/                    # طبقة البيانات
│   ├── models/             # نماذج البيانات
│   │   ├── user_model.dart
│   │   ├── hotel_model.dart
│   │   └── booking_model.dart
│   ├── repositories/       # مستودعات البيانات
│   │   ├── auth_repository.dart
│   │   └── hotel_repository.dart
│   └── services/           # الخدمات
│       └── api_service.dart
├── domain/                  # منطق الأعمال
│   ├── entities/           # الكيانات
│   └── usecases/           # حالات الاستخدام
├── presentation/            # واجهة المستخدم
│   ├── screens/            # الشاشات
│   │   ├── auth/
│   │   ├── home/
│   │   ├── hotels/
│   │   └── booking/
│   ├── providers/          # إدارة الحالة
│   │   ├── auth_provider.dart
│   │   └── hotel_provider.dart
│   └── widgets/            # مكونات مشتركة
│       ├── custom_button.dart
│       └── loading_widget.dart
└── l10n/                    # الترجمة
    ├── app_ar.arb
    └── app_en.arb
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

# الانتقال إلى مجلد Frontend
cd frontend/travelify_app
```

### 2️⃣ متطلبات التشغيل

```bash
✅ Flutter SDK 3.0.0+
✅ Dart 3.0.0+
✅ Android Studio / Xcode
✅ Git
```

### 3️⃣ الإعداد الأولي

```bash
# التأكد من تثبيت Flutter
flutter --version

# تثبيت المتطلبات
flutter pub get

# التحقق من الأجهزة المتاحة
flutter devices

# تشغيل التطبيق
flutter run

# تشغيل على جهاز محدد
flutter run -d <device_id>
```

### 4️⃣ إنشاء Branch جديد للعمل

```bash
# أنشئ branch جديد من dev
git checkout -b feature/your-feature-name

# مثال:
git checkout -b feature/add-booking-screen
git checkout -b fix/login-validation
```

### 3️⃣ إعداد الاتصال بـ Backend

```dart
// lib/core/constants/api_endpoints.dart

class ApiEndpoints {
  // Base URL - عدله حسب عنوان Backend
  static const String baseUrl = 'http://10.0.2.2:8000'; // Android Emulator
  // static const String baseUrl = 'http://localhost:8000'; // iOS Simulator
  // static const String baseUrl = 'https://api.travelify.com'; // Production
  
  // Auth Endpoints
  static const String login = '$baseUrl/api/auth/login/';
  static const String register = '$baseUrl/api/auth/register/';
  static const String profile = '$baseUrl/api/auth/profile/';
  
  // Hotels Endpoints
  static const String hotels = '$baseUrl/api/hotels/';
  static String hotelDetail(int id) => '$baseUrl/api/hotels/$id/';
  
  // Bookings Endpoints
  static const String bookings = '$baseUrl/api/bookings/';
}
```

---

## 🔌 التواصل مع API

### إعداد HTTP Client

```dart
// lib/core/network/api_client.dart

import 'package:dio/dio.dart';
import 'package:shared_preferences/shared_preferences.dart';

class ApiClient {
  late Dio _dio;
  
  ApiClient() {
    _dio = Dio(BaseOptions(
      baseUrl: ApiEndpoints.baseUrl,
      connectTimeout: const Duration(seconds: 30),
      receiveTimeout: const Duration(seconds: 30),
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
      },
    ));
    
    // إضافة Interceptor للـ Token
    _dio.interceptors.add(InterceptorsWrapper(
      onRequest: (options, handler) async {
        final token = await _getToken();
        if (token != null) {
          options.headers['Authorization'] = 'Bearer $token';
        }
        return handler.next(options);
      },
      onError: (error, handler) async {
        if (error.response?.statusCode == 401) {
          // Token منتهي - حاول التحديث
          await _refreshToken();
        }
        return handler.next(error);
      },
    ));
  }
  
  Future<String?> _getToken() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getString('access_token');
  }
  
  Future<void> _refreshToken() async {
    // منطق تحديث Token
  }
  
  Dio get dio => _dio;
}
```

### نموذج البيانات

```dart
// lib/data/models/hotel_model.dart

class HotelModel {
  final int id;
  final String name;
  final String city;
  final String country;
  final double ratingAvg;
  final String? imageUrl;
  
  HotelModel({
    required this.id,
    required this.name,
    required this.city,
    required this.country,
    required this.ratingAvg,
    this.imageUrl,
  });
  
  // من JSON إلى Object
  factory HotelModel.fromJson(Map<String, dynamic> json) {
    return HotelModel(
      id: json['id'],
      name: json['name'],
      city: json['city'],
      country: json['country'],
      ratingAvg: (json['rating_avg'] ?? 0).toDouble(),
      imageUrl: json['image_url'],
    );
  }
  
  // من Object إلى JSON
  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'name': name,
      'city': city,
      'country': country,
      'rating_avg': ratingAvg,
      'image_url': imageUrl,
    };
  }
}
```

### Repository Pattern

```dart
// lib/data/repositories/hotel_repository.dart

import 'package:dio/dio.dart';
import '../models/hotel_model.dart';
import '../../core/network/api_client.dart';

class HotelRepository {
  final ApiClient _apiClient;
  
  HotelRepository(this._apiClient);
  
  // جلب قائمة الفنادق
  Future<List<HotelModel>> getHotels({
    String? city,
    String? search,
  }) async {
    try {
      final response = await _apiClient.dio.get(
        ApiEndpoints.hotels,
        queryParameters: {
          if (city != null) 'city': city,
          if (search != null) 'search': search,
        },
      );
      
      final List<dynamic> data = response.data['results'];
      return data.map((json) => HotelModel.fromJson(json)).toList();
    } catch (e) {
      throw Exception('فشل في جلب الفنادق: $e');
    }
  }
  
  // جلب تفاصيل فندق
  Future<HotelModel> getHotelDetail(int id) async {
    try {
      final response = await _apiClient.dio.get(
        ApiEndpoints.hotelDetail(id),
      );
      return HotelModel.fromJson(response.data['data']);
    } catch (e) {
      throw Exception('فشل في جلب تفاصيل الفندق: $e');
    }
  }
}
```

---

## 🎨 إدارة الحالة (State Management)

### Provider Pattern

```dart
// lib/presentation/providers/hotel_provider.dart

import 'package:flutter/material.dart';
import '../../data/models/hotel_model.dart';
import '../../data/repositories/hotel_repository.dart';

class HotelProvider with ChangeNotifier {
  final HotelRepository _repository;
  
  List<HotelModel> _hotels = [];
  bool _isLoading = false;
  String? _error;
  
  List<HotelModel> get hotels => _hotels;
  bool get isLoading => _isLoading;
  String? get error => _error;
  
  HotelProvider(this._repository);
  
  Future<void> fetchHotels({String? city, String? search}) async {
    _isLoading = true;
    _error = null;
    notifyListeners();
    
    try {
      _hotels = await _repository.getHotels(city: city, search: search);
    } catch (e) {
      _error = e.toString();
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }
}
```

### استخدام Provider في الشاشة

```dart
// lib/presentation/screens/hotels/hotel_list_screen.dart

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../../providers/hotel_provider.dart';

class HotelListScreen extends StatefulWidget {
  @override
  State<HotelListScreen> createState() => _HotelListScreenState();
}

class _HotelListScreenState extends State<HotelListScreen> {
  @override
  void initState() {
    super.initState();
    // جلب البيانات عند فتح الشاشة
    Future.microtask(() => 
      context.read<HotelProvider>().fetchHotels()
    );
  }
  
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text('الفنادق')),
      body: Consumer<HotelProvider>(
        builder: (context, provider, child) {
          if (provider.isLoading) {
            return Center(child: CircularProgressIndicator());
          }
          
          if (provider.error != null) {
            return Center(child: Text(provider.error!));
          }
          
          return ListView.builder(
            itemCount: provider.hotels.length,
            itemBuilder: (context, index) {
              final hotel = provider.hotels[index];
              return HotelCard(hotel: hotel);
            },
          );
        },
      ),
    );
  }
}
```

---

## 🔐 المصادقة (Authentication)

### تخزين Token

```dart
// lib/data/services/auth_service.dart

import 'package:shared_preferences/shared_preferences.dart';

class AuthService {
  static const String _accessTokenKey = 'access_token';
  static const String _refreshTokenKey = 'refresh_token';
  
  // حفظ Tokens
  Future<void> saveTokens(String accessToken, String refreshToken) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString(_accessTokenKey, accessToken);
    await prefs.setString(_refreshTokenKey, refreshToken);
  }
  
  // جلب Access Token
  Future<String?> getAccessToken() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getString(_accessTokenKey);
  }
  
  // حذف Tokens (تسجيل خروج)
  Future<void> clearTokens() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove(_accessTokenKey);
    await prefs.remove(_refreshTokenKey);
  }
  
  // التحقق من تسجيل الدخول
  Future<bool> isLoggedIn() async {
    final token = await getAccessToken();
    return token != null;
  }
}
```

### Auth Provider

```dart
// lib/presentation/providers/auth_provider.dart

import 'package:flutter/material.dart';
import '../../data/repositories/auth_repository.dart';
import '../../data/services/auth_service.dart';

class AuthProvider with ChangeNotifier {
  final AuthRepository _repository;
  final AuthService _authService;
  
  bool _isAuthenticated = false;
  bool _isLoading = false;
  
  bool get isAuthenticated => _isAuthenticated;
  bool get isLoading => _isLoading;
  
  AuthProvider(this._repository, this._authService) {
    _checkAuthStatus();
  }
  
  Future<void> _checkAuthStatus() async {
    _isAuthenticated = await _authService.isLoggedIn();
    notifyListeners();
  }
  
  Future<bool> login(String email, String password) async {
    _isLoading = true;
    notifyListeners();
    
    try {
      final response = await _repository.login(email, password);
      await _authService.saveTokens(
        response['access'],
        response['refresh'],
      );
      _isAuthenticated = true;
      return true;
    } catch (e) {
      return false;
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }
  
  Future<void> logout() async {
    await _authService.clearTokens();
    _isAuthenticated = false;
    notifyListeners();
  }
}
```

---

## 🎨 واجهة المستخدم

### الألوان والثيمات

```dart
// lib/core/constants/app_colors.dart

import 'package:flutter/material.dart';

class AppColors {
  static const Color primary = Color(0xFF1E88E5);
  static const Color secondary = Color(0xFFFF6F00);
  static const Color background = Color(0xFFF5F5F5);
  static const Color text = Color(0xFF212121);
  static const Color error = Color(0xFFD32F2F);
}
```

```dart
// lib/core/constants/app_themes.dart

import 'package:flutter/material.dart';
import 'app_colors.dart';

class AppThemes {
  static ThemeData lightTheme = ThemeData(
    primaryColor: AppColors.primary,
    scaffoldBackgroundColor: AppColors.background,
    appBarTheme: AppBarTheme(
      backgroundColor: AppColors.primary,
      elevation: 0,
    ),
    elevatedButtonTheme: ElevatedButtonThemeData(
      style: ElevatedButton.styleFrom(
        backgroundColor: AppColors.primary,
        padding: EdgeInsets.symmetric(horizontal: 32, vertical: 16),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(8),
        ),
      ),
    ),
  );
}
```

### مكونات مخصصة

```dart
// lib/presentation/widgets/custom_button.dart

import 'package:flutter/material.dart';

class CustomButton extends StatelessWidget {
  final String text;
  final VoidCallback onPressed;
  final bool isLoading;
  
  const CustomButton({
    required this.text,
    required this.onPressed,
    this.isLoading = false,
  });
  
  @override
  Widget build(BuildContext context) {
    return ElevatedButton(
      onPressed: isLoading ? null : onPressed,
      child: isLoading
          ? SizedBox(
              height: 20,
              width: 20,
              child: CircularProgressIndicator(
                strokeWidth: 2,
                valueColor: AlwaysStoppedAnimation<Color>(Colors.white),
              ),
            )
          : Text(text),
    );
  }
}
```

---

## 🌍 دعم اللغات (Localization)

### إعداد الترجمة

```dart
// lib/l10n/app_ar.arb
{
  "appTitle": "ترافيلفاي",
  "login": "تسجيل الدخول",
  "email": "البريد الإلكتروني",
  "password": "كلمة المرور",
  "hotels": "الفنادق",
  "bookings": "الحجوزات"
}
```

```dart
// lib/l10n/app_en.arb
{
  "appTitle": "Travelify",
  "login": "Login",
  "email": "Email",
  "password": "Password",
  "hotels": "Hotels",
  "bookings": "Bookings"
}
```

### استخدام الترجمة

```dart
import 'package:flutter_gen/gen_l10n/app_localizations.dart';

// في Widget
Text(AppLocalizations.of(context)!.appTitle)
```

---

## 🔄 التكامل مع Backend

### ⚠️ قواعد مهمة جداً - اقرأها بعناية!

#### 🚫 ممنوع منعاً باتاً:
1. **تغيير API Endpoints** بدون تنسيق مع Backend
2. **تخزين Tokens في الكود** (استخدم SecureStorage)
3. **تجاهل معالجة الأخطاء** (كل طلب يحتاج try-catch)
4. **Hard-code Base URL** في أكثر من مكان
5. **إرسال بيانات حساسة في Logs**

#### ✅ مطلوب دائماً:
1. **استخدام نفس بنية JSON** التي يرسلها Backend
2. **معالجة شاملة للأخطاء** (انظر الأمثلة أدناه)
3. **JWT Token في Header** لكل طلب يحتاج مصادقة
4. **Timeout Settings** مناسبة (30 ثانية)
5. **Retry Logic** للطلبات الفاشلة

---

## 🛡️ معالجة الأخطاء الشاملة (Error Handling)

### 1️⃣ إنشاء Error Handler مركزي

```dart
// lib/core/network/error_handler.dart

import 'package:dio/dio.dart';

class ErrorHandler {
  static String handleError(dynamic error) {
    if (error is DioException) {
      return _handleDioError(error);
    } else {
      return 'حدث خطأ غير متوقع';
    }
  }
  
  static String _handleDioError(DioException error) {
    switch (error.type) {
      case DioExceptionType.connectionTimeout:
        return 'انتهت مهلة الاتصال. تحقق من اتصالك بالإنترنت';
      
      case DioExceptionType.sendTimeout:
        return 'فشل إرسال البيانات. حاول مرة أخرى';
      
      case DioExceptionType.receiveTimeout:
        return 'استغرق الخادم وقتاً طويلاً للرد';
      
      case DioExceptionType.badResponse:
        return _handleStatusCode(error.response?.statusCode);
      
      case DioExceptionType.cancel:
        return 'تم إلغاء الطلب';
      
      case DioExceptionType.connectionError:
        return 'لا يوجد اتصال بالإنترنت';
      
      default:
        return 'حدث خطأ غير متوقع';
    }
  }
  
  static String _handleStatusCode(int? statusCode) {
    switch (statusCode) {
      case 400:
        return 'البيانات المدخلة غير صحيحة';
      case 401:
        return 'يجب تسجيل الدخول أولاً';
      case 403:
        return 'ليس لديك صلاحية للقيام بهذا الإجراء';
      case 404:
        return 'العنصر المطلوب غير موجود';
      case 429:
        return 'تم تجاوز الحد المسموح من الطلبات';
      case 500:
        return 'خطأ في الخادم. حاول لاحقاً';
      case 503:
        return 'الخدمة غير متاحة مؤقتاً';
      default:
        return 'حدث خطأ (كود: $statusCode)';
    }
  }
  
  // استخراج رسالة الخطأ من Backend
  static String getBackendErrorMessage(DioException error) {
    try {
      final data = error.response?.data;
      if (data is Map<String, dynamic>) {
        // Backend يرسل: {"success": false, "error": {"message": "..."}}
        if (data['error'] != null && data['error']['message'] != null) {
          return data['error']['message'];
        }
        // أو رسالة مباشرة
        if (data['message'] != null) {
          return data['message'];
        }
      }
    } catch (e) {
      // إذا فشل parsing، استخدم الرسالة الافتراضية
    }
    return _handleStatusCode(error.response?.statusCode);
  }
}
```

### 2️⃣ تحديث API Client مع معالجة متقدمة

```dart
// lib/core/network/api_client.dart

import 'package:dio/dio.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import 'error_handler.dart';
import 'dart:developer' as developer;

class ApiClient {
  late Dio _dio;
  final _storage = FlutterSecureStorage();
  
  ApiClient() {
    _dio = Dio(BaseOptions(
      baseUrl: ApiEndpoints.baseUrl,
      connectTimeout: const Duration(seconds: 30),
      receiveTimeout: const Duration(seconds: 30),
      sendTimeout: const Duration(seconds: 30),
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
      },
    ));
    
    _setupInterceptors();
  }
  
  void _setupInterceptors() {
    _dio.interceptors.add(InterceptorsWrapper(
      onRequest: (options, handler) async {
        // إضافة Token
        final token = await _getToken();
        if (token != null) {
          options.headers['Authorization'] = 'Bearer $token';
        }
        
        // Logging في وضع التطوير فقط
        developer.log(
          'REQUEST[${options.method}] => ${options.path}',
          name: 'API',
        );
        
        return handler.next(options);
      },
      
      onResponse: (response, handler) {
        developer.log(
          'RESPONSE[${response.statusCode}] => ${response.requestOptions.path}',
          name: 'API',
        );
        return handler.next(response);
      },
      
      onError: (error, handler) async {
        developer.log(
          'ERROR[${error.response?.statusCode}] => ${error.requestOptions.path}',
          name: 'API',
          error: error.message,
        );
        
        // معالجة 401 - Token منتهي
        if (error.response?.statusCode == 401) {
          // محاولة تحديث Token
          final refreshed = await _refreshToken();
          if (refreshed) {
            // إعادة المحاولة
            return handler.resolve(await _retry(error.requestOptions));
          } else {
            // فشل التحديث - توجيه للـ Login
            await _handleUnauthorized();
          }
        }
        
        return handler.next(error);
      },
    ));
  }
  
  Future<String?> _getToken() async {
    return await _storage.read(key: 'access_token');
  }
  
  Future<bool> _refreshToken() async {
    try {
      final refreshToken = await _storage.read(key: 'refresh_token');
      if (refreshToken == null) return false;
      
      final response = await _dio.post(
        '/api/auth/refresh/',
        data: {'refresh': refreshToken},
      );
      
      if (response.statusCode == 200) {
        final newAccessToken = response.data['access'];
        await _storage.write(key: 'access_token', value: newAccessToken);
        return true;
      }
    } catch (e) {
      developer.log('فشل تحديث Token', name: 'API', error: e);
    }
    return false;
  }
  
  Future<Response> _retry(RequestOptions requestOptions) async {
    final options = Options(
      method: requestOptions.method,
      headers: requestOptions.headers,
    );
    return _dio.request(
      requestOptions.path,
      data: requestOptions.data,
      queryParameters: requestOptions.queryParameters,
      options: options,
    );
  }
  
  Future<void> _handleUnauthorized() async {
    // حذف Tokens
    await _storage.deleteAll();
    // يمكن إضافة Navigation للـ Login هنا
    // أو استخدام Event Bus لإخطار التطبيق
  }
  
  Dio get dio => _dio;
}
```

### 3️⃣ استخدام معالجة الأخطاء في Repository

```dart
// lib/data/repositories/hotel_repository.dart

import 'package:dio/dio.dart';
import '../models/hotel_model.dart';
import '../../core/network/api_client.dart';
import '../../core/network/error_handler.dart';

class HotelRepository {
  final ApiClient _apiClient;
  
  HotelRepository(this._apiClient);
  
  Future<List<HotelModel>> getHotels({
    String? city,
    String? search,
  }) async {
    try {
      final response = await _apiClient.dio.get(
        ApiEndpoints.hotels,
        queryParameters: {
          if (city != null) 'city': city,
          if (search != null) 'search': search,
        },
      );
      
      // التحقق من نجاح العملية
      if (response.data['success'] == true) {
        final List<dynamic> results = response.data['data']['results'];
        return results.map((json) => HotelModel.fromJson(json)).toList();
      } else {
        throw Exception(response.data['error']['message']);
      }
      
    } on DioException catch (e) {
      // استخدام Error Handler
      final errorMessage = ErrorHandler.getBackendErrorMessage(e);
      throw Exception(errorMessage);
    } catch (e) {
      throw Exception('حدث خطأ غير متوقع: $e');
    }
  }
  
  Future<HotelModel> getHotelDetail(int id) async {
    try {
      final response = await _apiClient.dio.get(
        ApiEndpoints.hotelDetail(id),
      );
      
      if (response.data['success'] == true) {
        return HotelModel.fromJson(response.data['data']);
      } else {
        throw Exception(response.data['error']['message']);
      }
      
    } on DioException catch (e) {
      final errorMessage = ErrorHandler.getBackendErrorMessage(e);
      throw Exception(errorMessage);
    } catch (e) {
      throw Exception('فشل في جلب تفاصيل الفندق');
    }
  }
}
```

### 4️⃣ معالجة الأخطاء في Provider

```dart
// lib/presentation/providers/hotel_provider.dart

import 'package:flutter/material.dart';
import '../../data/models/hotel_model.dart';
import '../../data/repositories/hotel_repository.dart';

class HotelProvider with ChangeNotifier {
  final HotelRepository _repository;
  
  List<HotelModel> _hotels = [];
  bool _isLoading = false;
  String? _error;
  
  List<HotelModel> get hotels => _hotels;
  bool get isLoading => _isLoading;
  String? get error => _error;
  bool get hasError => _error != null;
  
  HotelProvider(this._repository);
  
  Future<void> fetchHotels({String? city, String? search}) async {
    _isLoading = true;
    _error = null;
    notifyListeners();
    
    try {
      _hotels = await _repository.getHotels(city: city, search: search);
      _error = null;
    } catch (e) {
      _error = e.toString().replaceAll('Exception: ', '');
      _hotels = [];
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }
  
  void clearError() {
    _error = null;
    notifyListeners();
  }
}
```

### 5️⃣ عرض الأخطاء في UI

```dart
// lib/presentation/screens/hotels/hotel_list_screen.dart

import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../../providers/hotel_provider.dart';
import '../../widgets/error_widget.dart';

class HotelListScreen extends StatefulWidget {
  @override
  State<HotelListScreen> createState() => _HotelListScreenState();
}

class _HotelListScreenState extends State<HotelListScreen> {
  @override
  void initState() {
    super.initState();
    Future.microtask(() => 
      context.read<HotelProvider>().fetchHotels()
    );
  }
  
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text('الفنادق')),
      body: Consumer<HotelProvider>(builder: (context, provider, child) {
        // حالة التحميل
        if (provider.isLoading) {
          return Center(child: CircularProgressIndicator());
        }
        
        // حالة الخطأ
        if (provider.hasError) {
          return CustomErrorWidget(
            message: provider.error!,
            onRetry: () => provider.fetchHotels(),
          );
        }
        
        // حالة فارغة
        if (provider.hotels.isEmpty) {
          return Center(
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Icon(Icons.hotel_outlined, size: 64, color: Colors.grey),
                SizedBox(height: 16),
                Text('لا توجد فنادق متاحة'),
              ],
            ),
          );
        }
        
        // عرض البيانات
        return RefreshIndicator(
          onRefresh: () => provider.fetchHotels(),
          child: ListView.builder(
            itemCount: provider.hotels.length,
            itemBuilder: (context, index) {
              final hotel = provider.hotels[index];
              return HotelCard(hotel: hotel);
            },
          ),
        );
      }),
    );
  }
}
```

### 6️⃣ Widget مخصص للأخطاء

```dart
// lib/presentation/widgets/error_widget.dart

import 'package:flutter/material.dart';

class CustomErrorWidget extends StatelessWidget {
  final String message;
  final VoidCallback? onRetry;
  
  const CustomErrorWidget({
    required this.message,
    this.onRetry,
  });
  
  @override
  Widget build(BuildContext context) {
    return Center(
      child: Padding(
        padding: EdgeInsets.all(24),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(
              Icons.error_outline,
              size: 64,
              color: Colors.red[300],
            ),
            SizedBox(height: 16),
            Text(
              message,
              textAlign: TextAlign.center,
              style: TextStyle(
                fontSize: 16,
                color: Colors.grey[700],
              ),
            ),
            if (onRetry != null) ..[
              SizedBox(height: 24),
              ElevatedButton.icon(
                onPressed: onRetry,
                icon: Icon(Icons.refresh),
                label: Text('إعادة المحاولة'),
              ),
            ],
          ],
        ),
      ),
    );
  }
}
```

---

## ⚠️ التنبيهات والمخاطر الحرجة

### 🔴 مخاطر عالية (Critical)

#### 1. تخزين Token بشكل غير آمن
**المخاطرة:** اختراق أمني
```dart
// ❌ خطر أمني كارثي
final prefs = await SharedPreferences.getInstance();
await prefs.setString('token', accessToken);  // غير آمن!
```

**الحل:**
```dart
// ✅ استخدم Flutter Secure Storage
import 'package:flutter_secure_storage/flutter_secure_storage.dart';

final storage = FlutterSecureStorage();
await storage.write(key: 'access_token', value: accessToken);
```

#### 2. عدم معالجة 401 Unauthorized
**المخاطرة:** المستخدم يبقى عالق في التطبيق
```dart
// ❌ خطر: Token منتهي والمستخدم لا يعرف
try {
  final response = await dio.get('/api/hotels/');
} catch (e) {
  print('خطأ');  // لا شيء يحدث!
}
```

**الحل:**
```dart
// ✅ معالجة صحيحة
if (error.response?.statusCode == 401) {
  await _clearTokens();
  Navigator.pushReplacementNamed(context, '/login');
}
```

#### 3. Hard-coded Base URL
**المخاطرة:** صعوبة التبديل بين Development و Production
```dart
// ❌ خطر
final response = await dio.get('http://10.0.2.2:8000/api/hotels/');
```

**الحل:**
```dart
// ✅ استخدم Environment Variables
// lib/core/constants/api_endpoints.dart
class ApiEndpoints {
  static const String baseUrl = String.fromEnvironment(
    'API_BASE_URL',
    defaultValue: 'http://10.0.2.2:8000',
  );
}

// ثم شغل التطبيق:
// flutter run --dart-define=API_BASE_URL=https://api.travelify.com
```

### 🟡 مخاطر متوسطة (Medium)

#### 4. عدم استخدام Timeout
**المخاطرة:** التطبيق يتجمد
```dart
// ❌ بدون timeout
final dio = Dio();
```

**الحل:**
```dart
// ✅ مع timeout
final dio = Dio(BaseOptions(
  connectTimeout: Duration(seconds: 30),
  receiveTimeout: Duration(seconds: 30),
));
```

#### 5. تجاهل حالة الإنترنت
**المخاطرة:** تجربة مستخدم سيئة
```dart
// ✅ تحقق من الاتصال أولاً
import 'package:connectivity_plus/connectivity_plus.dart';

Future<bool> hasInternetConnection() async {
  final connectivityResult = await Connectivity().checkConnectivity();
  return connectivityResult != ConnectivityResult.none;
}

// قبل أي طلب
if (!await hasInternetConnection()) {
  throw Exception('لا يوجد اتصال بالإنترنت');
}
```

### 🟢 أفضل الممارسات (Best Practices)

#### 6. استخدام Loading States
```dart
enum LoadingState { initial, loading, success, error }

class HotelProvider with ChangeNotifier {
  LoadingState _state = LoadingState.initial;
  
  LoadingState get state => _state;
  bool get isLoading => _state == LoadingState.loading;
  bool get hasError => _state == LoadingState.error;
}
```

#### 7. Retry Logic
```dart
Future<T> retryRequest<T>(
  Future<T> Function() request, {
  int maxAttempts = 3,
}) async {
  int attempts = 0;
  while (attempts < maxAttempts) {
    try {
      return await request();
    } catch (e) {
      attempts++;
      if (attempts >= maxAttempts) rethrow;
      await Future.delayed(Duration(seconds: attempts * 2));
    }
  }
  throw Exception('فشلت جميع المحاولات');
}
```

---

## 🧪 الاختبارات

### Unit Tests

```dart
// test/data/models/hotel_model_test.dart

import 'package:flutter_test/flutter_test.dart';
import 'package:travelify_app/data/models/hotel_model.dart';

void main() {
  group('HotelModel', () {
    test('should create HotelModel from JSON', () {
      final json = {
        'id': 1,
        'name': 'Test Hotel',
        'city': 'Cairo',
        'country': 'Egypt',
        'rating_avg': 4.5,
      };
      
      final hotel = HotelModel.fromJson(json);
      
      expect(hotel.id, 1);
      expect(hotel.name, 'Test Hotel');
      expect(hotel.ratingAvg, 4.5);
    });
  });
}
```

### Widget Tests

```dart
// test/presentation/widgets/custom_button_test.dart

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:travelify_app/presentation/widgets/custom_button.dart';

void main() {
  testWidgets('CustomButton shows text', (tester) async {
    await tester.pumpWidget(
      MaterialApp(
        home: Scaffold(
          body: CustomButton(
            text: 'Test',
            onPressed: () {},
          ),
        ),
      ),
    );
    
    expect(find.text('Test'), findsOneWidget);
  });
}
```

### تشغيل الاختبارات

```bash
# جميع الاختبارات
flutter test

# اختبار محدد
flutter test test/data/models/hotel_model_test.dart

# مع تقرير التغطية
flutter test --coverage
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
git checkout -b feature/add-payment-screen
git checkout -b fix/image-loading
```

#### 2️⃣ أثناء العمل

```bash
# إضافة التغييرات
git add .

# عمل Commit مع رسالة واضحة
git commit -m "feat: add payment screen UI"
git commit -m "fix: resolve image caching issue"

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
5. أضف Screenshots للـ UI changes
6. اطلب Review من المسؤولين
7. انتظر الموافقة والدمج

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
git commit -m "feat: add hotel booking flow"
git commit -m "fix: resolve login button alignment"
git commit -m "refactor: optimize image loading"
```

---

## 📱 البناء والاختبار المحلي

### Android

```bash
# بناء APK للاختبار
flutter build apk --debug

# الملف سيكون في: build/app/outputs/flutter-apk/
```

### iOS

```bash
# بناء للاختبار
flutter build ios --debug

# الملف سيكون في: build/ios/iphoneos/
```

**⚠️ ملاحظة:** البناء للإنتاج (Release) يتم من قبل فريق Stage 1 فقط.

---

## 🚨 الأخطاء الشائعة

### خطأ الاتصال بـ Backend

```dart
// استخدم العنوان الصحيح:
// Android Emulator: http://10.0.2.2:8000
// iOS Simulator: http://localhost:8000
// Real Device: http://192.168.x.x:8000
```

### خطأ CORS

```
تأكد من أن Backend يسمح بـ CORS
في Django settings:
CORS_ALLOW_ALL_ORIGINS = True
```

---

## 📚 الموارد

- [Flutter Docs](https://docs.flutter.dev/)
- [Dart Docs](https://dart.dev/guides)
- [Provider Package](https://pub.dev/packages/provider)
- [Dio Package](https://pub.dev/packages/dio)

---

## ✅ Checklist شامل قبل Push

### 🔍 قبل كتابة الكود
```
☐ قراءة المتطلبات بعناية
☐ التأكد من فهم API Response Structure
☐ مراجعة API Documentation
☐ التنسيق مع Backend إذا لزم الأمر
```

### 💻 أثناء كتابة الكود
```
☐ استخدام Dart Best Practices
☐ كتابة Comments للكود المعقد
☐ معالجة جميع الأخطاء المحتملة
☐ استخدام const للـ Widgets الثابتة
☐ تجنب Hard-coded Values
☐ استخدام Secure Storage للـ Tokens
```

### 🧪 قبل الـ Commit
```
☐ تشغيل: flutter analyze
☐ تشغيل: flutter test
☐ التحقق من عدم وجود Warnings
☐ اختبار على Android Emulator
☐ اختبار على iOS Simulator
☐ اختبار حالات الخطأ (No Internet, 401, 500)
☐ اختبار Loading States
```

### 📝 قبل إنشاء Pull Request
```
☐ كتابة Commit Messages واضحة
☐ مراجعة الكود (Self Code Review)
☐ التأكد من عدم وجود print() statements
☐ التأكد من عدم وجود TODO غير محلولة
☐ حذف الكود المعلق (Commented Code)
☐ التأكد من تحديث pubspec.yaml إذا أضفت package
☐ التأكد من عدم رفع ملفات حساسة
☐ اختبار على Android و iOS
```

### 🔄 بعد Push وإنشاء PR
```
☐ كتابة وصف واضح للـ Pull Request
☐ إضافة Screenshots للتغييرات في UI
☐ ربط PR بـ Issue المتعلق (إن وجد)
☐ طلب Code Review من المسؤولين
☐ الرد على ملاحظات المراجعين
☐ إخطار فريق Backend إذا كان هناك تغييرات في API Integration
```

### ⚠️ تنبيهات خاصة - اقرأها بعناية!
```
☐ إذا غيرت API Integration: راجع مع Backend أولاً
☐ إذا أضفت Package جديد: تأكد من التوافق مع المشروع
☐ إذا غيرت Navigation: اختبر جميع المسارات
☐ إذا غيرت State Management: اختبر جميع الحالات
☐ لا تدمج PR بنفسك - انتظر موافقة المسؤولين
☐ لا تعمل Push مباشر على dev أو main
```

---

## 🤝 التواصل والتنسيق

### مع فريق Backend
- **عند حاجة endpoint جديد**: اطلب منهم قبل 48 ساعة
- **عند تغيير في API Response**: تأكد من التحديث
- **عند مشكلة في البيانات**: راجع معهم فوراً
- **عند خطأ 401/403/500**: أبلغهم بالتفاصيل

### مع فريق Frontend
- **عند تغيير في Shared Components**: أخبر الفريق
- **عند إضافة Package جديد**: ناقش مع الفريق
- **عند مشكلة تقنية**: اسأل في قناة الفريق

### مع المسؤولين (Stage 1)
- **عند الانتهاء من Feature**: أنشئ Pull Request
- **عند الحاجة لـ API Keys**: اطلب القيم الصحيحة
- **عند مشكلة في الـ Build**: أبلغهم فوراً

### 📢 قنوات التواصل
- **GitHub Issues**: للمشاكل والـ Bugs
- **Pull Requests**: للمراجعة والنقاش
- **قناة الفريق**: للتنسيق اليومي

---

**تم إعداده بواسطة فريق Travelify © 2025**
