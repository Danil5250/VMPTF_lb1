from django.db import models

#Створив додаток
#python manage.py startapp articles
#після створення моделі, зареєстувати articles в головному додатку settings.py INSTALLED_APPS


#після оновлення Article потрібно постійно виконувати наступні команди
# python manage.py makemigrations
# python manage.py migrate


# Після створення моделі зареєстрував міграцію
# міграція виконується раз при старті додатку
# тобто ми перетворюємо модель як код на таблицю в БД


#Рівень 2
#додаємо поле Автор
#виконуємо
# python manage.py makemigrations
# python manage.py migrate

#при виконанні міграції над полем виникає помилка
#author = models.CharField(max_length=200)
#оскільки задано що поле не може бути пустим і обов'язкове отже задамо що поле може бути пустим 
# і не зрозуміло чим заполнити author для старих записів
#It is impossible to add a non-nullable field 'author' to article without specifying a default. This is because the database needs something to populate existing rows.
#Please select a fix:
# 1) Provide a one-off default now (will be set on all existing rows with a null value for this column)
# 2) Quit and manually define a default value in models.py.
#Select an option: (обрав 2)

#власноруч прописав, що допускається NULL (або можна прописати дефолтне значення default="Unknown")
#null = БД може зберігати NULL
#blank Django допускає пусте поле
#author = models.CharField(max_length=200, null=True, blank=True)

#виконуємо
# python manage.py makemigrations
# python manage.py migrate

class Article (models.Model):
    title = models.CharField(max_length=255)
    text = models.TextField()
    publish_day = models.DateTimeField(auto_now_add=True)
    
    #null = БД може зберігати NULL
    #blank Django допускає пусте поле
    author = models.CharField(max_length=200, null=True, blank=True)
    
  
    # for displaying this object = show title
    def __str__(self):
        return self.title