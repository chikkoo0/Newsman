from rest_framework.routers import DefaultRouter
from News.urls import path
from .views import NewsListAPIView

urlpatterns=[
 path('', NewsListAPIView.as_view(), name='News-list')
]