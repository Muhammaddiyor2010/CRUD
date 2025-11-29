from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Item
from .serializers import ItemSerializer


class ItemViewSet(viewsets.ModelViewSet):
    """A simple ViewSet for CRUD operations on Items (List, Retrieve, Create, Update, Delete)."""
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    permission_classes = [AllowAny]


@api_view(['GET'])
def ApiOverview(request):
    api_urls = {
        'items_list': '/api/items/',
        'item_detail': '/api/items/<id>/',
        'Add': '/api/items/ (POST)',
        'Update': '/api/items/<id>/ (PUT/PATCH)',
        'Delete': '/api/items/<id>/ (DELETE)'
    }
    return Response(api_urls)