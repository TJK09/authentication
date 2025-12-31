from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status 
from .serializers import RegisterSerializers

class RegisterAPI(APIView):
    def post(self, request):
        serializer = RegisterSerializers(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            {"User created successfully"},
            status=status.HTTP_201_CREATED
            )

class ViewAPI(APIView):
    permission_classes= [IsAuthenticated]

    def get(self, request):
        user = request.user
        return Response({
            'username': user.username,
            'email': user.email,
        })

