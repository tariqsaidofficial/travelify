import 'dart:ui';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../data/services/storage_service.dart';

// Locale notifier
class LocaleNotifier extends StateNotifier<Locale> {

  LocaleNotifier(this._storageService) : super(const Locale('en', 'US')) {
    _loadLocale();
  }
  final StorageService _storageService;
  static const String _localeKey = 'app_locale';

  Future<void> _loadLocale() async {
    try {
      final localeString = await _storageService.getString(_localeKey);
      if (localeString != null) {
        state = _localeFromString(localeString);
      }
    } catch (e) {
      // If loading fails, keep default English locale
    }
  }

  Future<void> setLocale(Locale locale) async {
    state = locale;
    await _storageService.setString(_localeKey, _localeToString(locale));
  }

  Future<void> toggleLanguage() async {
    if (state.languageCode == 'en') {
      await setLocale(const Locale('ar', 'SA'));
    } else {
      await setLocale(const Locale('en', 'US'));
    }
  }

  String _localeToString(Locale locale) {
    return '${locale.languageCode}_${locale.countryCode}';
  }

  Locale _localeFromString(String localeString) {
    final parts = localeString.split('_');
    if (parts.length == 2) {
      return Locale(parts[0], parts[1]);
    }
    return const Locale('en', 'US');
  }
}

// Locale provider
final localeProvider = StateNotifierProvider<LocaleNotifier, Locale>((ref) {
  return LocaleNotifier(StorageServiceImpl());
});

// Convenience providers
final isArabicProvider = Provider<bool>((ref) {
  final locale = ref.watch(localeProvider);
  return locale.languageCode == 'ar';
});

final isEnglishProvider = Provider<bool>((ref) {
  final locale = ref.watch(localeProvider);
  return locale.languageCode == 'en';
});

final currentLanguageProvider = Provider<String>((ref) {
  final locale = ref.watch(localeProvider);
  return locale.languageCode == 'ar' ? 'العربية' : 'English';
});

final textDirectionProvider = Provider<TextDirection>((ref) {
  final locale = ref.watch(localeProvider);
  return locale.languageCode == 'ar' ? TextDirection.rtl : TextDirection.ltr;
});

// Language helper class
class LanguageHelper {
  static const List<Locale> supportedLocales = [
    Locale('en', 'US'),
    Locale('ar', 'SA'),
  ];

  static const Map<String, String> languageNames = {
    'en': 'English',
    'ar': 'العربية',
  };

  static const Map<String, String> countryNames = {
    'US': 'United States',
    'SA': 'Saudi Arabia',
  };

  static String getLanguageName(String languageCode) {
    return languageNames[languageCode] ?? languageCode;
  }

  static String getCountryName(String countryCode) {
    return countryNames[countryCode] ?? countryCode;
  }

  static String getDisplayName(Locale locale) {
    final language = getLanguageName(locale.languageCode);
    final country = getCountryName(locale.countryCode ?? '');
    return country.isNotEmpty ? '$language ($country)' : language;
  }

  static bool isRTL(Locale locale) {
    return locale.languageCode == 'ar';
  }

  static TextDirection getTextDirection(Locale locale) {
    return isRTL(locale) ? TextDirection.rtl : TextDirection.ltr;
  }

  static Locale getOppositeLocale(Locale currentLocale) {
    if (currentLocale.languageCode == 'ar') {
      return const Locale('en', 'US');
    } else {
      return const Locale('ar', 'SA');
    }
  }
}
