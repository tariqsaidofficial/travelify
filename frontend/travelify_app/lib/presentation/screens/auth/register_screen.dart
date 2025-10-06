import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../core/constants/app_strings.dart';
import '../../../core/constants/app_colors.dart';
import '../../../core/routes/route_names.dart';
import '../../../core/utils/validators.dart';
import '../../../core/utils/helpers.dart';
import '../../providers/auth_provider.dart';
import '../../widgets/custom_button.dart';
import '../../widgets/custom_text_field.dart';

class RegisterScreen extends ConsumerStatefulWidget {
  const RegisterScreen({super.key});

  @override
  ConsumerState<RegisterScreen> createState() => _RegisterScreenState();
}

class _RegisterScreenState extends ConsumerState<RegisterScreen> {
  final _formKey = GlobalKey<FormState>();
  final _firstNameController = TextEditingController();
  final _lastNameController = TextEditingController();
  final _emailController = TextEditingController();
  final _phoneController = TextEditingController();
  final _passwordController = TextEditingController();
  final _confirmPasswordController = TextEditingController();
  bool _obscurePassword = true;
  bool _obscureConfirmPassword = true;
  bool _acceptTerms = false;

  @override
  void dispose() {
    _firstNameController.dispose();
    _lastNameController.dispose();
    _emailController.dispose();
    _phoneController.dispose();
    _passwordController.dispose();
    _confirmPasswordController.dispose();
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
      appBar: AppBar(
        title: const Text(AppStrings.register),
        leading: IconButton(
          icon: const Icon(Icons.arrow_back),
          onPressed: () => context.pop(),
        ),
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(24.0),
          child: Form(
            key: _formKey,
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                // Header
                _buildHeader(),
                
                const SizedBox(height: 32),
                
                // First Name Field
                CustomTextField(
                  controller: _firstNameController,
                  label: AppStrings.firstName,
                  hint: 'Enter your first name',
                  prefixIcon: Icons.person_outlined,
                  validator: Validators.name,
                  enabled: !authState.isLoading,
                  textCapitalization: TextCapitalization.words,
                ),
                
                const SizedBox(height: 16),
                
                // Last Name Field
                CustomTextField(
                  controller: _lastNameController,
                  label: AppStrings.lastName,
                  hint: 'Enter your last name',
                  prefixIcon: Icons.person_outlined,
                  validator: Validators.name,
                  enabled: !authState.isLoading,
                  textCapitalization: TextCapitalization.words,
                ),
                
                const SizedBox(height: 16),
                
                // Email Field
                EmailTextField(
                  controller: _emailController,
                  validator: Validators.email,
                  enabled: !authState.isLoading,
                ),
                
                const SizedBox(height: 16),
                
                // Phone Field
                PhoneTextField(
                  controller: _phoneController,
                  validator: Validators.phoneNumber,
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
                  validator: Validators.password,
                  enabled: !authState.isLoading,
                ),
                
                const SizedBox(height: 16),
                
                // Confirm Password Field
                CustomTextField(
                  controller: _confirmPasswordController,
                  label: AppStrings.confirmPassword,
                  hint: 'Confirm your password',
                  obscureText: _obscureConfirmPassword,
                  prefixIcon: Icons.lock_outlined,
                  suffixIcon: IconButton(
                    icon: Icon(
                      _obscureConfirmPassword ? Icons.visibility : Icons.visibility_off,
                    ),
                    onPressed: () {
                      setState(() {
                        _obscureConfirmPassword = !_obscureConfirmPassword;
                      });
                    },
                  ),
                  validator: (value) => Validators.confirmPassword(
                    value,
                    _passwordController.text,
                  ),
                  enabled: !authState.isLoading,
                ),
                
                const SizedBox(height: 16),
                
                // Terms and Conditions
                _buildTermsAndConditions(),
                
                const SizedBox(height: 32),
                
                // Register Button
                CustomButton(
                  text: AppStrings.createAccount,
                  onPressed: authState.isLoading || !_acceptTerms ? null : _handleRegister,
                  isLoading: authState.isLoading,
                ),
                
                const SizedBox(height: 24),
                
                // Divider
                _buildDivider(),
                
                const SizedBox(height: 24),
                
                // Social Login Buttons
                _buildSocialLoginButtons(),
                
                const SizedBox(height: 32),
                
                // Login Link
                _buildLoginLink(),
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
        Text(
          'Create Account',
          style: Theme.of(context).textTheme.headlineMedium?.copyWith(
            fontWeight: FontWeight.bold,
            color: AppColors.textPrimary,
          ),
        ),
        
        const SizedBox(height: 8),
        
        Text(
          'Sign up to get started with ${AppStrings.appName}',
          style: Theme.of(context).textTheme.bodyMedium?.copyWith(
            color: AppColors.textSecondary,
          ),
          textAlign: TextAlign.center,
        ),
      ],
    );
  }

  Widget _buildTermsAndConditions() {
    return Row(
      children: [
        Checkbox(
          value: _acceptTerms,
          onChanged: (value) {
            setState(() {
              _acceptTerms = value ?? false;
            });
          },
          activeColor: AppColors.primary,
        ),
        Expanded(
          child: Wrap(
            children: [
              const Text('I agree to the '),
              GestureDetector(
                onTap: () {
                  // TODO: Navigate to terms of service
                  Helpers.showWarningSnackBar(context, 'Terms of Service coming soon!');
                },
                child: const Text(
                  AppStrings.termsOfService,
                  style: TextStyle(
                    color: AppColors.primary,
                    decoration: TextDecoration.underline,
                  ),
                ),
              ),
              const Text(' and '),
              GestureDetector(
                onTap: () {
                  // TODO: Navigate to privacy policy
                  Helpers.showWarningSnackBar(context, 'Privacy Policy coming soon!');
                },
                child: const Text(
                  AppStrings.privacyPolicy,
                  style: TextStyle(
                    color: AppColors.primary,
                    decoration: TextDecoration.underline,
                  ),
                ),
              ),
            ],
          ),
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
    return Column(
      children: [
        // Google Register
        OutlinedButton.icon(
          onPressed: () {
            // TODO: Implement Google register
            Helpers.showWarningSnackBar(context, 'Google registration coming soon!');
          },
          icon: const Icon(Icons.g_mobiledata, color: AppColors.google),
          label: const Text('Sign up with Google'),
          style: OutlinedButton.styleFrom(
            padding: const EdgeInsets.symmetric(vertical: 12),
          ),
        ),
        
        const SizedBox(height: 12),
        
        // Apple Register (iOS only)
        if (Helpers.isIOS)
          OutlinedButton.icon(
            onPressed: () {
              // TODO: Implement Apple register
              Helpers.showWarningSnackBar(context, 'Apple registration coming soon!');
            },
            icon: const Icon(Icons.apple, color: AppColors.black),
            label: const Text('Sign up with Apple'),
            style: OutlinedButton.styleFrom(
              padding: const EdgeInsets.symmetric(vertical: 12),
            ),
          ),
      ],
    );
  }

  Widget _buildLoginLink() {
    return Row(
      mainAxisAlignment: MainAxisAlignment.center,
      children: [
        Text(
          AppStrings.alreadyHaveAccount,
          style: Theme.of(context).textTheme.bodyMedium,
        ),
        TextButton(
          onPressed: () {
            context.pop();
          },
          child: const Text(
            AppStrings.login,
            style: TextStyle(fontWeight: FontWeight.w600),
          ),
        ),
      ],
    );
  }

  Future<void> _handleRegister() async {
    if (!_formKey.currentState!.validate()) {
      return;
    }

    if (!_acceptTerms) {
      Helpers.showErrorSnackBar(
        context,
        'Please accept the terms and conditions to continue',
      );
      return;
    }

    Helpers.hideKeyboard(context);

    final userData = {
      'first_name': _firstNameController.text.trim(),
      'last_name': _lastNameController.text.trim(),
      'email': _emailController.text.trim(),
      'phone_number': _phoneController.text.trim(),
      'password': _passwordController.text,
    };

    final success = await ref.read(authProvider.notifier).register(userData);

    if (success) {
      Helpers.showSuccessSnackBar(context, AppStrings.registrationSuccessful);
    }
  }
}
