from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.services import get_user_profile


class ProfileView(APIView):

    def get(self, request):
        return Response(get_user_profile(request.user))