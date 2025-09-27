from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from django.http.response import HttpResponseRedirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout





class LoginView(APIView):
    def get(self, request, *args, **kwargs):
        user = request.user
        if user.is_authenticated:
            return Response(f"Hello, {user.username or user.email}! You’re logged in via SAML.")
        return HttpResponseRedirect("/saml2/login/")


def user_logout(request):
    logout(request)
    return HttpResponse(status=status.HTTP_200_OK)

def home(request):
    user = request.user
    if user.is_authenticated:
        return HttpResponse(f"Hello, {user.username or user.email}! You’re logged in via SAML.")
    return HttpResponse("Hello! <a href='/saml2/login/'>Login with SAML</a>")


from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

@login_required
def whoami(request):
    u = request.user
    return JsonResponse({
        "username": u.username,
        "email": getattr(u, "email", ""),
        "first_name": getattr(u, "first_name", ""),
        "last_name": getattr(u, "last_name", "")
    })