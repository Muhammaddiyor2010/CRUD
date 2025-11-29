from rest_framework import serializers
from .models import Item

class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        # include id for read/update/delete operations
        fields = ('id', 'category', 'subcategory', 'name', 'amount')
