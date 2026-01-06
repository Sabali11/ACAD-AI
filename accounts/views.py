from rest_framework.decorators import api_view
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema

# Create your views here

@extend_schema(
    request=None,  
    responses=None  
)
@api_view(['POST'])
def register_student(request):
    return Response({"message": "register_student stub"})


@extend_schema(
    request=None,  
    responses=None  
)
@api_view(['POST'])
def login_student(request):
    return Response({"message": "login_student stub"})


@extend_schema(
    responses=None  
)
@api_view(['GET'])
def profile(request):
    return Response({"message": "profile stub"})
