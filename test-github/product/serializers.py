from rest_framework import serializers
from category.serializers import CategorySerializer
from .models import Category, Product

class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only = True)

    category_id = serializers.PrimaryKeyRelatedField(
        queryset = Category.objects.all(),
        source = 'category',
        write_only = True
    )

    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'price',
            'created_at',
            'updated_at',
            'category',
            'category_id'
        
        ]
