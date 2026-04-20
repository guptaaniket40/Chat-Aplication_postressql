from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Message
from .serializers import MessageSerializer

class ChatAPI(APIView):

    def get(self, request):
        room = request.GET.get('room')

        if room:
            messages = Message.objects.filter(room=room).order_by('timestamp')
        else:
            messages = Message.objects.all()

        serializer = MessageSerializer(messages, many=True)
        return Response(serializer.data)
 
