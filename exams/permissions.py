from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsExaminerOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        # Read-only requests are allowed for anyone
        if request.method in SAFE_METHODS:
            return True
        # Must be authenticated and role == EXAMINER
        return request.user.is_authenticated and request.user.role == 'EXAMINER'
