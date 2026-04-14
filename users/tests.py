# type: ignore
from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from rest_framework.test import APIClient

from users.models import User, Role
from perm.models import BusinessElement, AccessRoleRule

class AuthTests(TestCase):

    def setUp(self):
        self.client = APIClient()

        # roles
        self.user_role = Role.objects.create(name="user")
        self.admin_role = Role.objects.create(name="admin")

        # business element
        self.products = BusinessElement.objects.create(name="products")

        # permissions (user can read)
        AccessRoleRule.objects.create(
            role=self.user_role,
            element=self.products,
            read_all_permission=True
        )

    def test_register(self):
        response = self.client.post("/register/", {
            "first_name": "testis",
            "last_name": "testisis",
            "email": "testis@test.com",
            "password": "123456",
            "repeat_password": "123456"
        })

        self.assertEqual(response.status_code, 200)
        self.assertTrue(User.objects.filter(email="testis@test.com").exists())


    def test_login_success(self):
        user = User.objects.create(
            first_name="testis",
            last_name="testisis",
            email="testis@test.com",
            #password_hash="$2b$12$testhash",
            role=self.user_role
        )

        # set real password
        from authentication.utils import hash_password
        user.password_hash = hash_password("123456")
        user.save()

        response = self.client.post("/login/", {
            "email": "testis@test.com",
            "password": "123456"
        })

        self.assertEqual(response.status_code, 200)
        self.assertIn("token", response.data)

    def test_login_fail(self):
        response = self.client.post("/login/", {
            "email": "wrong@test.com",
            "password": "123456"
        })

        self.assertEqual(response.status_code, 401)

    def test_products_authorized(self):
        from authentication.jwt import generate_token
        from authentication.utils import hash_password

        user = User.objects.create(
           first_name="testis",
            last_name="testisis",
            email="testis@test.com",
            password_hash=hash_password("123456"),
            role=self.user_role
        )

        token = generate_token(user.id)

        response = self.client.get(
            "/products/",
            HTTP_AUTHORIZATION=f"Bearer {token}"
        )

        self.assertEqual(response.status_code, 200)
    
    def test_products_no_token(self):
        response = self.client.get("/products/")
        self.assertEqual(response.status_code, 401)
    
    def test_products_forbidden(self):
        from authentication.jwt import generate_token
        from authentication.utils import hash_password

        # create role WITHOUT permissions
        no_perm_role = Role.objects.create(name="guest")

        user = User.objects.create(
            first_name="Guest",
            last_name="User",
            email="guest@test.com",
            password_hash=hash_password("123456"),
            role=no_perm_role
        )

        token = generate_token(user.id)

        response = self.client.get(
            "/products/",
            HTTP_AUTHORIZATION=f"Bearer {token}"
        )

        self.assertEqual(response.status_code, 403)