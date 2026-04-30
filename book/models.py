from django.db import models


class Author(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Comment(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    is_sticker = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    page = models.IntegerField()
    comment = models.ManyToManyField(Comment, related_name='books')
    author = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, related_name='books')

    def __str__(self):
        return self.name
