from rest_framework import serializers
from .models import Message, Product

class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = '__all__'

class ProductSerializers(serializer.ModelSerialzer):
    class Meta:
        model = Product 
        fields = '__all__'     