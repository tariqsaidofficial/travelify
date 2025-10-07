import 'package:dartz/dartz.dart';
import '../../../core/errors/failures.dart';
import '../../entities/user_entity.dart';
import '../../repositories/auth_repository.dart';

class LoginUseCase {

  LoginUseCase(this.repository);
  final AuthRepository repository;

  Future<Either<Failure, UserEntity>> call(LoginParams params) async {
    return repository.login(params.email, params.password);
  }
}

class LoginParams {

  LoginParams({
    required this.email,
    required this.password,
  });
  final String email;
  final String password;
}
