from django.shortcuts import get_object_or_404, render

from .models import Article

from rest_framework import generics
from .serializers import ArticleSerializer


def author_articles(request, author):
    
    # Використовуємо ORM фільтруємо статті за знайденим автором
    articles = Article.objects.filter(author = author)
    
    # Передаємо дані в шаблон через словник контексту
    return render(request, 'author_list.html', {
        'author': author,
        'articles': articles
    })

def article_list(request):
    articles = Article.objects.all().order_by('-publish_day')
    return render(request, 'article_list.html', {'articles': articles})

def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    return render(request, 'article_detail.html', {'article': article})

#обробляє запит до API
# до цього у якості обробників використовували Function-Based Views (FBV) зараз Class-Based Views (CBV)
#оскільки ми успадкувались від шаблона generics.ListAPIView, то перетворюємо клас на функцію (отримуємо багато готового
# функціоналу)
class ArticleListAPIView(generics.ListAPIView):
    #Django ORM для доступу до даних отримуємо всі Article
    queryset = Article.objects.all()
    #серіалізуємо об'єкт даних для відправки у браузер
    serializer_class = ArticleSerializer