from requests import Response ,APIView
from product.models import Product
from product.serializers import productSerializer

class ProductView(APIView):
    def get(self, request):
        products = Product.objects.all()
        serializer = productSerializer(products, many=True)
        return Response(serializer.data)
    def post(self, request):
        serializer = productSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

class ProductDetailView(APIView):
    def get_object(self, pk):
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            raise Response(status=404)

    def get(self, request, pk):
        product = self.get_object(pk)
        serializer = productSerializer(product)
        return Response(serializer.data)

    def put(self, request, pk):
        product = self.get_object(pk)
        serializer = productSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, pk):
        product = self.get_object(pk)
        product.delete()
        return Response(status=204)
