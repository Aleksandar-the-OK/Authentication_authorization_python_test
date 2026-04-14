#type: ignore
from rest_framework.views import APIView
from rest_framework.response import Response

from users.models import User, Role
from authentication.utils import hash_password, check_password
from authentication.jwt import generate_token

from perm.services import check_permission


class RegisterView(APIView):

    def post(self, request):
        data = request.data

        if data["password"] != data["repeat_password"]:
            return Response({"error": "Passwords do not match"}, status=400)

        role = Role.objects.get(name="user")

        user = User.objects.create(
            first_name=data["first_name"],
            last_name=data["last_name"],
            middle_name=data.get("middle_name"),
            email=data["email"],
            password_hash=hash_password(data["password"]),
            role=role
        )

        return Response({"message": "User created", "user_id": user.id})


class LoginView(APIView):

    def post(self, request):
        data = request.data

        try:
            user = User.objects.get(email=data["email"])
        except User.DoesNotExist:
            return Response({"error": "Invalid credentials"}, status=401)

        if not check_password(data["password"], user.password_hash):
            return Response({"error": "Invalid credentials"}, status=401)

        token = generate_token(user.id)

        return Response({"token": token})
    
class ProductView(APIView):

    def get(self, request):

        if not request.custom_user:
            return Response(status=401)  # 🔥 FIX HERE

        allowed, status = check_permission(
            request.custom_user,
            "products",
            "read"
        )

        if not allowed:
            return Response(status=status)

        return Response({
            "products": ["apple", "banana", "orange"]
        })
        
class LogoutView(APIView):

    def post(self, request):
        return Response({"message": "Logged out (delete token on client)"})
    
class ProfileView(APIView):

    def get(self, request):
        user = request.custom_user

        if not user:
            return Response(status=401)

        return Response({
            "id": user.id,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
        })

    def put(self, request):
        user = request.custom_user

        if not user:
            return Response(status=401)

        data = request.data

        user.first_name = data.get("first_name", user.first_name)
        user.last_name = data.get("last_name", user.last_name)
        user.middle_name = data.get("middle_name", user.middle_name)

        user.save()

        return Response({"message": "Profile updated"})
    
class DeleteUserView(APIView):

    def delete(self, request):
        user = request.custom_user

        if not user:
            return Response(status=401)

        user.is_active = False
        user.save()

        return Response({"message": "User deactivated"})