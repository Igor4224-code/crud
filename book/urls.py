from django.urls import path

from .views import BookListView, BookDetailView, BookView

urlpatterns = [
    path('', BookListView.as_view(), name='book_list'),
    path('<int:pk>/', BookDetailView.as_view(), name='book_detail'),
    path('view_set/', BookView.as_view({'get': 'list', 'post': 'create'}), name='book-list'),
    path('view_set/<int:pk>/', BookView.as_view({
        'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'
}), name='book-detail'),
]
