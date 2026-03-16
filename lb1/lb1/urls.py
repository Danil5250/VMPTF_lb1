"""
URL configuration for lb1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from articles.views import ArticleListAPIView, author_articles, article_list, article_detail

urlpatterns = [
    path('admin/', admin.site.urls),
    path('author/<str:author>/', author_articles, name = 'author_articles'),
    path('', article_list, name='article_list'),
    #define third parameter: у коді буде легше позначати це посилання (не потірбно вказувати url повністю)
    path('article/<int:pk>/', article_detail, name='article_detail'),
    #ArticleListAPIView.as_view() = створюється новий екземпляр класу та викликаємо фукцію повернення даних
    path('api/articles', ArticleListAPIView.as_view(), name='article_api_list')
]
