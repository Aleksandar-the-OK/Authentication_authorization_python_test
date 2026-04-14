from perm.models import AccessRoleRule, BusinessElement


def check_permission(user, element_name, action, is_owner=False):

    if not user:
        return False, 401

    try:
        element = BusinessElement.objects.get(name=element_name)
        rule = AccessRoleRule.objects.get(role=user.role, element=element)
    except:
        return False, 403

    if action == "read":
        allowed = rule.read_all_permission or (rule.read_permission and is_owner)

    elif action == "create":
        allowed = rule.create_permission

    elif action == "update":
        allowed = rule.update_all_permission or (rule.update_permission and is_owner)

    elif action == "delete":
        allowed = rule.delete_all_permission or (rule.delete_permission and is_owner)

    else:
        return False, 403

    return (allowed, 200 if allowed else 403)