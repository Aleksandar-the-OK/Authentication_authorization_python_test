from django.contrib import admin
from django.urls import path

from users.views import RegisterView, LoginView, ProductView, LogoutView, ProfileView, DeleteUserView
from perm.views import ManagePermissionsView


urlpatterns = [
    path('admin/', admin.site.urls),

    path('register/', RegisterView.as_view()),
    path('login/', LoginView.as_view()),
    path('products/', ProductView.as_view()),
    path('logout/', LogoutView.as_view()),
    path('profile/', ProfileView.as_view()),
    path('delete/', DeleteUserView.as_view()),
    path('permissions/', ManagePermissionsView.as_view()),
]