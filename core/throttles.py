from rest_framework.throttling import SimpleRateThrottle


class AuthRateThrottle(SimpleRateThrottle):
    scope = "auth"

    def get_cache_key(self, request, view):
        return self.get_ident(request)


class TaskCreateThrottle(SimpleRateThrottle):
    scope = "task_create"

    def get_cache_key(self, request, view):
        if not request.user.is_authenticated:
            return None
        return f"task-create-{request.user.id}"


class TaskListThrottle(SimpleRateThrottle):
    scope = "task_list"

    def get_cache_key(self, request, view):
        if not request.user.is_authenticated:
            return None
        return f"task-list-{request.user.id}"


class DefaultUserThrottle(SimpleRateThrottle):
    scope = "default_user"

    def get_cache_key(self, request, view):
        if not request.user.is_authenticated:
            return None
        return f"user-{request.user.id}"
