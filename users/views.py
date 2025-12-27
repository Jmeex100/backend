# users/views.py 
from django.core.mail import EmailMultiAlternatives
from rest_framework.generics import CreateAPIView, RetrieveUpdateAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import send_mail
from django.conf import settings
from rest_framework.authtoken.models import Token
from .serializers import RegisterSerializer, UserSerializer
from .models import User

class RegisterView(CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        token = Token.objects.create(user=user)
        return Response({
            'token': token.key,
            'user': UserSerializer(user, context=self.get_serializer_context()).data
        })

class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        if not email or not password:
            return Response({'error': 'Email and password are required'}, status=400)
        
        user = User.objects.filter(email=email).first()
        if user and user.check_password(password):
            token, created = Token.objects.get_or_create(user=user)
            return Response({
                'token': token.key,
                'user': UserSerializer(user).data
            })
        return Response({'error': 'Invalid credentials'}, status=400)

class ProfileView(RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user
# users/views.py
class PasswordResetRequestView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get('email')
        if not email:
            return Response({'error': 'Email is required'}, status=status.HTTP_400_BAD_REQUEST)
       
        try:
            user = User.objects.get(email=email)
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = default_token_generator.make_token(user)

            # Reset URL
            reset_url = f"http://localhost:8100/reset-password-confirm?uid={uid}&token={token}"

            # Email subject and sender
            subject = 'Password Reset Request'
            from_email = settings.DEFAULT_FROM_EMAIL
            to_email = [user.email]

            # Plain text fallback
            text_content = f"""
            Hello {user.username},

            We received a request to reset your password for your Project DC account.

            Reset your password using the link below:
            {reset_url}

            If you didn't request this, just ignore this email.
            """

            # HTML content
            html_content = f"""
            <html>
            <body style="font-family: Arial, sans-serif; line-height:1.6; color:#333;">
            <h2 style="color:#007bff;">Password Reset Request</h2>
            <p>Hello {user.username},</p>
            <p>We received a request to reset your password for your <strong>Project DC App</strong> account.</p>
            <p style="text-align:center;">
                <a href="{reset_url}" style="
                display:inline-block;
                padding:10px 20px;
                font-size:16px;
                color:#fff;
                background-color:#007bff;
                text-decoration:none;
                border-radius:5px;
                ">Reset Password</a>
            </p>
            <p>If you didn't request this, you can safely ignore this email.</p>
            <hr>
            <p style="font-size:12px; color:#999;">Project DC Team</p>
            </body>
            </html>
            """

            # Send email
            email_message = EmailMultiAlternatives(subject, text_content, from_email, to_email)
            email_message.attach_alternative(html_content, "text/html")
            email_message.send(fail_silently=False)
            
            return Response({'message': 'Password reset email sent successfully'})
        except User.DoesNotExist:
            # Security: Don't reveal if email exists
            return Response({'message': 'Password reset email sent successfully'}, status=status.HTTP_200_OK)
        except Exception as e:
            # Log the error for debugging
            print(f"Email sending failed: {str(e)}")  # Will show in server console
            return Response({'error': f'Failed to send email: {str(e)}'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
class PasswordResetConfirmView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        uidb64 = request.data.get('uid')
        token = request.data.get('token')
        new_password = request.data.get('new_password')
        
        if not (uidb64 and token and new_password):
            return Response({'error': 'Missing required fields'}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            uid = force_str(urlsafe_base64_decode(uidb64))
            user = User.objects.get(pk=uid)
            if default_token_generator.check_token(user, token):
                user.set_password(new_password)
                user.save()
                # Optionally revoke existing tokens or sessions
                Token.objects.filter(user=user).delete()
                return Response({'message': 'Password reset successful'})
            else:
                return Response({'error': 'Invalid token  since  you used it '}, status=status.HTTP_400_BAD_REQUEST)
        except (TypeError, ValueError, OverflowError, User.DoesNotExist):
            return Response({'error': 'Invalid request'}, status=status.HTTP_400_BAD_REQUEST)