from django.urls import path, include
from rest_framework import routers

from .views import BookListView, BookDetailView, BookView

router = routers.DefaultRouter()
router.register(r'books', BookView)

urlpatterns = [
    # path('', BookListView.as_view(), name='book_list'),
    # path('<int:pk>/', BookDetailView.as_view(), name='book_detail'),
    path('', include(router.urls), name='book-list'),
]
