from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response

from perm.models import AccessRoleRule, BusinessElement
from users.models import Role


class ManagePermissionsView(APIView):

    def post(self, request):
        user = request.custom_user

        if not user:
            return Response(status=401)

        if user.role.name != "admin":
            return Response({"error": "Forbidden"}, status=403)

        data = request.data

        role = Role.objects.get(name=data["role"])
        element = BusinessElement.objects.get(name=data["element"])

        rule, _ = AccessRoleRule.objects.get_or_create(
            role=role,
            element=element
        )

        rule.read_permission = data.get("read_permission", False)
        rule.read_all_permission = data.get("read_all_permission", False)
        rule.create_permission = data.get("create_permission", False)
        rule.update_permission = data.get("update_permission", False)
        rule.update_all_permission = data.get("update_all_permission", False)
        rule.delete_permission = data.get("delete_permission", False)
        rule.delete_all_permission = data.get("delete_all_permission", False)

        rule.save()

        return Response({"message": "Permissions updated"})