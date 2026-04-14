from users.models import User
from authentication.jwt import decode_token


class AuthMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        auth_header = request.headers.get("Authorization")

        request.custom_user = None  # IMPORTANT (do NOT touch request.user)

        if auth_header and auth_header.startswith("Bearer "):
            token = auth_header.split(" ")[1]

            try:
                payload = decode_token(token)
                user = User.objects.get(id=payload["user_id"], is_active=True)
                request.custom_user = user
            except:
                request.custom_user = None

        return self.get_response(request)