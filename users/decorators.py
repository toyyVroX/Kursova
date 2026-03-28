from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

def role_required(role):
    def decorator(view_func):
        @login_required
        def _wrapped_view(request, *args, **kwargs):
            if request.user.role == role or request.user.role == 'admin':
                return view_func(request, *args, **kwargs)
            return HttpResponseForbidden("Доступ заборонено")
        return _wrapped_view
    return decorator