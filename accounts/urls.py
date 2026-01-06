# myproject/accounts/urls.py
from django.urls import path
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.reverse import reverse
from rest_framework.permissions import AllowAny
from .views import RegisterAPIView, LoginAPIView, LogoutAPIView, CurrentUserAPIView
from rest_framework_simplejwt.views import TokenRefreshView

@api_view(['GET'])
@permission_classes([AllowAny])
def api_root(request, format=None):
    """
    Simple API root that lists the auth endpoints.
    Visit /api/auth/ in browser to see clickable links.
    """
    return Response({
        'register': reverse('register', request=request, format=format),
        'login': reverse('login', request=request, format=format),
        'logout': reverse('logout', request=request, format=format),
        'me': reverse('current_user', request=request, format=format),
        'token_refresh': reverse('token_refresh', request=request, format=format),
    })


urlpatterns = [
    # API root for GET /api/auth/
    path('', api_root, name='api_root'),

    # Auth endpoints
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),
    path('logout/', LogoutAPIView.as_view(), name='logout'),
    path('me/', CurrentUserAPIView.as_view(), name='current_user'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
