import 'dart:io';

abstract class NetworkInfo {
  Future<bool> get isConnected;
  Stream<bool> get onConnectivityChanged;
}

class NetworkInfoImpl implements NetworkInfo {
  @override
  Future<bool> get isConnected async {
    try {
      final result = await InternetAddress.lookup('google.com');
      return result.isNotEmpty && result[0].rawAddress.isNotEmpty;
    } on SocketException catch (_) {
      return false;
    }
  }
  
  @override
  Stream<bool> get onConnectivityChanged {
    // This is a simplified implementation
    // In a real app, you might want to use connectivity_plus package
    return Stream.periodic(
      const Duration(seconds: 5),
      (_) => isConnected,
    ).asyncMap((future) => future);
  }
}
