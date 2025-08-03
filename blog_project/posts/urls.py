from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),
    path('category/<str:category_name>/', views.category_view, name='category_detail'),
    path('tag/<str:tag_name>/', views.tag_view, name='tag_detail'),
    path('search/', views.search_view, name='search_results'),
    path('add_dummy_data/', views.add_dummy_data, name='add_dummy_data'),
]
