from django.urls import path,include
from rest_framework.routers import SimpleRouter,DefaultRouter

from .views import (CarBrandViewSet,
                    CarViewSet,
                    CommentViewSet,
    # CarBrandListCreateAPIView,
    # CarBrandDetailAPIView,
    # CarListCreateAPIView,
    # CarDetailAPIView,
    # CommentAPIView,
    # CommentDetailAPIView,
)

router = DefaultRouter()
router.register('brands', CarBrandViewSet)
router.register('cars', CarViewSet, basename='car')
router.register('comments', CommentViewSet)



urlpatterns = [
    path('', include(router.urls)),
    # path('brands/', CarBrandViewSet.as_view({'get': 'list', 'post': 'create'})),
    # path('brands/<int:pk>/', CarBrandViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'})),

    # path('cars/', CarViewSet.as_view({'get': 'list', 'post': 'create'})),
    # path('cars/<int:pk>/', CarViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'})),
    # # path('cars/brand/<int:brand_id>/', CarDetailAPIView.as_view()),

    path('cars/<int:car_id>/comments/', CommentViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('cars/<int:car_id>/comments/<int:pk>/', CommentViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'})),
]