from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated,DjangoModelPermissionsOrAnonReadOnly
from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter,OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import CursorPagination,LimitOffsetPagination,PageNumberPagination

from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

from .permissions import MyIsAuthenticatedOrReadOnly, MyIsAuthenticatedOrUpdateDeleteRead
from .models import CarBrand, Car,Comment
from .serializers import CarBrandSerializer, CarSerializer,CommentSerializer,CarBrandSerializerForDetail

class CarBrandPagination(PageNumberPagination):
    page_size = 2

class CommentPagination(CursorPagination):
    page_size = 2
    ordering = ['text']

class CarBrandViewSet(ModelViewSet):
    queryset = CarBrand.objects.all().prefetch_related('car_set')
    serializer_class = CarBrandSerializer
    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ['name', 'country']
    ordering_fields = ['name']
    filterset_fields = ['name']
    pagination_class = CarBrandPagination
    # permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.kwargs.get('pk'):
            return CarBrandSerializerForDetail
        return self.serializer_class


class CarViewSet(ModelViewSet):
    
    serializer_class = CarSerializer
    

    def get_queryset(self):
        queryset = Car.objects.all().select_related('brand').only('id', 'name', 'price', 'brand')
        brand_id = self.kwargs.get('brand_id')
        brand_id = self.request.query_params.get('id')
        min_price = self.request.query_params.get('min_price')
        max_price = self.request.query_params.get('max_price')

        if brand_id:
            queryset = queryset.filter(brand_id=brand_id)

        if min_price:
            queryset = queryset.filter(price__gte=min_price)

        if max_price:
            queryset = queryset.filter(price__lte=max_price)

        if min_price and max_price:
            queryset = queryset.filter(price__gte=min_price, price__lte=max_price)
        return queryset

class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    pagination_class = CommentPagination

    def perform_create(self, serializer):
        serializer.validated_data["user"] = self.request.user
        serializer.validated_data["car_id"] = self.kwargs.get("car_id")
        serializer.save()


# class CarBrandListCreateAPIView(ListCreateAPIView):
#     queryset = CarBrand.objects.all()
#     serializer_class = CarBrandSerializer
#     permission_classes = [MyIsAuthenticatedOrReadOnly]

# class CarBrandDetailAPIView(RetrieveUpdateDestroyAPIView):
#     queryset = CarBrand.objects.all()
#     serializer_class = CarBrandSerializer
#     permission_classes = [MyIsAuthenticatedOrUpdateDeleteRead]


# class CarListCreateAPIView(ListCreateAPIView):
#     serializer_class = CarSerializer
#     permission_classes = [MyIsAuthenticatedOrReadOnly]

#     def get_queryset(self):
#         queryset = Car.objects.all()
#         brand_id = self.kwargs.get('brand_id')
#         brand_id = self.request.query_params.get('id')
#         min_price = self.request.query_params.get('min_price')
#         max_price = self.request.query_params.get('max_price')

#         if brand_id:
#             queryset = queryset.filter(brand_id=brand_id)

#         if min_price:
#             queryset = queryset.filter(price__gte=min_price)

#         if max_price:
#             queryset = queryset.filter(price__lte=max_price)

#         if min_price and max_price:
#             queryset = queryset.filter(price__gte=min_price, price__lte=max_price)
#         return queryset

# class CarDetailAPIView(RetrieveUpdateDestroyAPIView):
#     queryset = Car.objects.all()
#     serializer_class = CarSerializer
#     permission_classes = [MyIsAuthenticatedOrUpdateDeleteRead]


# class CommentAPIView(ListCreateAPIView):
#     queryset = Comment.objects.all()
#     serializer_class = CommentSerializer
#     permission_classes = [MyIsAuthenticatedOrReadOnly]

#     def perform_create(self, serializer):
#         serializer.validated_data["user"] = self.request.user
#         serializer.validated_data["car_id"] = self.kwargs.get("car_id")
#         serializer.save()

# class CommentDetailAPIView(RetrieveUpdateDestroyAPIView):
#     queryset = Comment.objects.all()
#     serializer_class = CommentSerializer
#     permission_classes = [MyIsAuthenticatedOrReadOnly]
