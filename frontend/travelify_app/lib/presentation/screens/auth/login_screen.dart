import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../core/constants/app_strings.dart';
import '../../../core/constants/app_colors.dart';
import '../../../core/routes/route_names.dart';
import '../../../core/utils/validators.dart';
import '../../../core/utils/helpers.dart';
import '../../providers/auth_provider.dart';
import '../../widgets/custom_text_field.dart';
import '../../widgets/loading_widget.dart';
import '../../widgets/mobile_optimized_button.dart';

class LoginScreen extends ConsumerStatefulWidget {
  const LoginScreen({super.key});

  @override
  ConsumerState<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends ConsumerState<LoginScreen> {
  final _formKey = GlobalKey<FormState>();
  final _emailController = TextEditingController();
  final _passwordController = TextEditingController();
  bool _obscurePassword = true;
  bool _rememberMe = false;

  @override
  void dispose() {
    _emailController.dispose();
    _passwordController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final authState = ref.watch(authProvider);
    
    // Listen to auth state changes
    ref.listen<AuthState>(authProvider, (previous, next) {
      if (next.error != null) {
        Helpers.showErrorSnackBar(context, next.error!);
      }
      
      if (next.isAuthenticated && !next.isLoading) {
        context.go(RouteNames.home);
      }
    });

    return Scaffold(
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.symmetric(horizontal: 16.0, vertical: 24.0), // Following mobile guidelines
          child: Form(
            key: _formKey,
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                const SizedBox(height: 60),
                
                // Logo and Title
                _buildHeader(),
                
                const SizedBox(height: 48),
                
                // Email Field
                CustomTextField(
                  controller: _emailController,
                  label: AppStrings.email,
                  hint: 'Enter your email',
                  keyboardType: TextInputType.emailAddress,
                  prefixIcon: Icons.email_outlined,
                  validator: Validators.email,
                  enabled: !authState.isLoading,
                ),
                
                const SizedBox(height: 16),
                
                // Password Field
                CustomTextField(
                  controller: _passwordController,
                  label: AppStrings.password,
                  hint: 'Enter your password',
                  obscureText: _obscurePassword,
                  prefixIcon: Icons.lock_outlined,
                  suffixIcon: IconButton(
                    icon: Icon(
                      _obscurePassword ? Icons.visibility : Icons.visibility_off,
                    ),
                    onPressed: () {
                      setState(() {
                        _obscurePassword = !_obscurePassword;
                      });
                    },
                  ),
                  validator: (value) => Validators.required(value, 'Password'),
                  enabled: !authState.isLoading,
                ),
                
                const SizedBox(height: 16),
                
                // Remember Me and Forgot Password
                _buildRememberMeAndForgotPassword(),
                
                const SizedBox(height: 32),
                
                // Login Button - Mobile Optimized
                MobileOptimizedButton(
                  text: AppStrings.login,
                  onPressed: authState.isLoading ? null : _handleLogin,
                  isLoading: authState.isLoading,
                  isPrimary: true,
                ),
                
                const SizedBox(height: 24),
                
                // Divider
                _buildDivider(),
                
                const SizedBox(height: 24),
                
                // Social Login Buttons
                _buildSocialLoginButtons(),
                
                const SizedBox(height: 32),
                
                // Sign Up Link
                _buildSignUpLink(),
              ],
            ),
          ),
        ),
      ),
    );
  }

  Widget _buildHeader() {
    return Column(
      children: [
        // Travelify Logo - using the correct logo
        Container(
          width: 120,
          height: 120,
          child: Image.asset(
            'assets/images/logo.png',
            fit: BoxFit.contain,
          ),
        ),
        
        const SizedBox(height: 24),
        
        // Email label following mobile guidelines
        Text(
          'Email',
          style: Theme.of(context).textTheme.bodyMedium?.copyWith(
            fontWeight: FontWeight.w500,
            color: Colors.grey[700],
            fontSize: 16, // Primary text size for mobile
          ),
        ),
        
        const SizedBox(height: 8),
      ],
    );
  }

  Widget _buildRememberMeAndForgotPassword() {
    return Row(
      children: [
        // Remember Me Checkbox
        Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            Checkbox(
              value: _rememberMe,
              onChanged: (value) {
                setState(() {
                  _rememberMe = value ?? false;
                });
              },
              activeColor: AppColors.primary,
            ),
            Text(
              'Remember me',
              style: TextStyle(
                fontSize: 14, // Label size for mobile
                color: Colors.grey[700],
              ),
            ),
          ],
        ),
        
        const Spacer(),
        
        // Forgot Password Link
        TextButton(
          onPressed: () {
            context.push(RouteNames.forgotPassword);
          },
          child: const Text(AppStrings.forgotPassword),
        ),
      ],
    );
  }

  Widget _buildDivider() {
    return Row(
      children: [
        const Expanded(child: Divider()),
        Padding(
          padding: const EdgeInsets.symmetric(horizontal: 16),
          child: Text(
            'OR',
            style: Theme.of(context).textTheme.bodySmall?.copyWith(
              color: AppColors.textSecondary,
            ),
          ),
        ),
        const Expanded(child: Divider()),
      ],
    );
  }

  Widget _buildSocialLoginButtons() {
    return Row(
      mainAxisAlignment: MainAxisAlignment.spaceEvenly,
      children: [
        // Facebook Login - Mobile Optimized
        MobileSocialButton(
          icon: Icons.facebook,
          backgroundColor: const Color(0xFF1877F2),
          iconColor: Colors.white,
          tooltip: 'Login with Facebook',
          onPressed: () {
            Helpers.showWarningSnackBar(context, 'Facebook login coming soon!');
          },
        ),
        
        // Google Login - Mobile Optimized
        MobileSocialButton(
          icon: Icons.g_mobiledata,
          backgroundColor: Colors.white,
          iconColor: const Color(0xFF4285F4),
          tooltip: 'Login with Google',
          onPressed: () {
            Helpers.showWarningSnackBar(context, 'Google login coming soon!');
          },
        ),
        
        // LinkedIn Login - Mobile Optimized
        MobileSocialButton(
          icon: Icons.business_center,
          backgroundColor: const Color(0xFF0A66C2),
          iconColor: Colors.white,
          tooltip: 'Login with LinkedIn',
          onPressed: () {
            Helpers.showWarningSnackBar(context, 'LinkedIn login coming soon!');
          },
        ),
      ],
    );
  }

  Widget _buildSignUpLink() {
    return Row(
      mainAxisAlignment: MainAxisAlignment.center,
      children: [
        Text(
          AppStrings.dontHaveAccount,
          style: Theme.of(context).textTheme.bodyMedium?.copyWith(
            fontSize: 14, // Label size for mobile
          ),
        ),
        TextButton(
          onPressed: () {
            context.push(RouteNames.register);
          },
          child: const Text(
            AppStrings.register,
            style: TextStyle(fontWeight: FontWeight.w600),
          ),
        ),
      ],
    );
  }

  Future<void> _handleLogin() async {
    if (!_formKey.currentState!.validate()) {
      return;
    }

    Helpers.hideKeyboard(context);

    final success = await ref.read(authProvider.notifier).login(
      _emailController.text.trim(),
      _passwordController.text,
    );

    if (success) {
      Helpers.showSuccessSnackBar(context, AppStrings.loginSuccessful);
    }
  }
}
