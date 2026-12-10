from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from shopping_list import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.shopping_list_view, name='shopping_list'),
    path('buy/<int:id>/', views.product_buy, name='product_buy'),
    path('delete/<int:id>/', views.product_delete, name='product_delete'),
    path('signup/<int:id>/', views.product_signup, name='product_signup'),
    path('resign/<int:id>/', views.product_resign, name='product_resign'),
    path('vote/<int:id>/', views.product_vote, name='product_vote'),
    path('comment/<int:id>/', views.add_comment, name='add_comment'),
    path('register/', views.register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(
        template_name='shopping_list/index.html',
        extra_context={'action': 'login'}
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('profile/', views.profile_view, name='profile'),
]