from rest_framework import serializers
from .models import Article

#Серіалізатор потрібен для відтворення складних даних моделі Article
class ArticleSerializer(serializers.ModelSerializer):
    #Meta зберігає інструкції для серіалізатора
    # з якою моделю працювати та які дані перетворювати в JSON
    class Meta:
        model = Article
        # поля, які будуть доступні в JSON
        fields = ['id', 'title', 'text', 'publish_day', 'author'] #'__all__'