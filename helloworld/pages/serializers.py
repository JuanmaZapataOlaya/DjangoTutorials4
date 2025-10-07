from rest_framework import serializers
from .models import Product  # Usa el modelo que quieras exponer

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'