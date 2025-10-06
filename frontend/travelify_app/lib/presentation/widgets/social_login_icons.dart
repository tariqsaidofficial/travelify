import 'package:flutter/material.dart';

class SocialLoginIcons extends StatelessWidget {
  final VoidCallback? onLinkedInPressed;
  final VoidCallback? onFacebookPressed;
  final VoidCallback? onGooglePressed;

  const SocialLoginIcons({
    super.key,
    this.onLinkedInPressed,
    this.onFacebookPressed,
    this.onGooglePressed,
  });

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisAlignment: MainAxisAlignment.spaceEvenly,
      children: [
        // LinkedIn
        _buildSocialIcon(
          onTap: onLinkedInPressed,
          child: Container(
            width: 48,
            height: 48,
            decoration: BoxDecoration(
              color: const Color(0xFF0A66C2),
              borderRadius: BorderRadius.circular(8),
            ),
            child: const Center(
              child: Text(
                'in',
                style: TextStyle(
                  color: Colors.white,
                  fontSize: 18,
                  fontWeight: FontWeight.bold,
                ),
              ),
            ),
          ),
        ),
        
        // Facebook
        _buildSocialIcon(
          onTap: onFacebookPressed,
          child: Container(
            width: 48,
            height: 48,
            decoration: const BoxDecoration(
              color: Color(0xFF1877F2),
              shape: BoxShape.circle,
            ),
            child: const Center(
              child: Text(
                'f',
                style: TextStyle(
                  color: Colors.white,
                  fontSize: 24,
                  fontWeight: FontWeight.bold,
                ),
              ),
            ),
          ),
        ),
        
        // Google
        _buildSocialIcon(
          onTap: onGooglePressed,
          child: Container(
            width: 48,
            height: 48,
            decoration: const BoxDecoration(
              shape: BoxShape.circle,
            ),
            child: CustomPaint(
              painter: GoogleLogoPainter(),
              size: const Size(48, 48),
            ),
          ),
        ),
      ],
    );
  }

  Widget _buildSocialIcon({
    required Widget child,
    VoidCallback? onTap,
  }) {
    return GestureDetector(
      onTap: onTap,
      child: Container(
        width: 48,
        height: 48,
        child: child,
      ),
    );
  }
}

class GoogleLogoPainter extends CustomPainter {
  @override
  void paint(Canvas canvas, Size size) {
    final paint = Paint()..style = PaintingStyle.fill;
    
    // Background circle
    paint.color = Colors.white;
    canvas.drawCircle(
      Offset(size.width / 2, size.height / 2),
      size.width / 2,
      paint,
    );
    
    // Border
    paint.color = Colors.grey.shade300;
    paint.style = PaintingStyle.stroke;
    paint.strokeWidth = 1;
    canvas.drawCircle(
      Offset(size.width / 2, size.height / 2),
      size.width / 2 - 0.5,
      paint,
    );
    
    // Google G
    paint.style = PaintingStyle.fill;
    
    // Blue part
    paint.color = const Color(0xFF4285F4);
    final bluePath = Path();
    bluePath.moveTo(size.width * 0.73, size.height * 0.5);
    bluePath.lineTo(size.width * 0.73, size.height * 0.42);
    bluePath.lineTo(size.width * 0.52, size.height * 0.42);
    bluePath.lineTo(size.width * 0.52, size.height * 0.58);
    bluePath.lineTo(size.width * 0.73, size.height * 0.58);
    bluePath.close();
    canvas.drawPath(bluePath, paint);
    
    // Red part
    paint.color = const Color(0xFFEA4335);
    final redPath = Path();
    redPath.addArc(
      Rect.fromCenter(
        center: Offset(size.width * 0.5, size.height * 0.5),
        width: size.width * 0.46,
        height: size.height * 0.46,
      ),
      -1.57,
      1.57,
    );
    canvas.drawPath(redPath, paint);
    
    // Yellow part
    paint.color = const Color(0xFFFBBC05);
    final yellowPath = Path();
    yellowPath.addArc(
      Rect.fromCenter(
        center: Offset(size.width * 0.5, size.height * 0.5),
        width: size.width * 0.46,
        height: size.height * 0.46,
      ),
      1.57,
      1.57,
    );
    canvas.drawPath(yellowPath, paint);
    
    // Green part
    paint.color = const Color(0xFF34A853);
    final greenPath = Path();
    greenPath.addArc(
      Rect.fromCenter(
        center: Offset(size.width * 0.5, size.height * 0.5),
        width: size.width * 0.46,
        height: size.height * 0.46,
      ),
      3.14,
      1.57,
    );
    canvas.drawPath(greenPath, paint);
  }

  @override
  bool shouldRepaint(covariant CustomPainter oldDelegate) => false;
}
