from django.db import models
from django.urls import reverse


class Genre(models.Model):
    name = models.CharField(max_length=200, help_text="Enter a book genre (e.g. Science Fiction)")

    def __str__(self):
        return self.name
 
#........................................................................
  
     
class Language(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

#........................................................................
 
 
class Author(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField(null=True, blank=True)
    date_of_death = models.DateField(null=True, blank=True)
    
    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'
    
    def get_absolute_url(self):
        return reverse("author_detail", kwargs={"pk": self.pk})
    
#........................................................................

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey('Author', on_delete=models.SET_NULL, null=True)
    summary = models.TextField(max_length=1000, help_text="Enter a brief description of the book")
    isbn = models.CharField('ISBN', max_length=13, unique=True)
    genre = models.ManyToManyField('Genre')
    language = models.ForeignKey('Language', on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse("book_detail", kwargs={"pk": self.pk})
    
#........................................................................

import uuid

class BookInstance(models.Model):
    id=models.UUIDField(primary_key=True, default=uuid.uuid4)
    book=models.ForeignKey('Book', on_delete=models.RESTRICT)
    imprint=models.CharField(max_length=200)
    due_back=models.DateField(null=True, blank=True)
    
    LOAN_STATUS=(
        ('m', 'Maintenance'),
        ('o', 'On loan'),
        ('a', 'Available'),
        ('r', 'Reserved'),
    )
    status=models.CharField(
        max_length=20,
        choices=LOAN_STATUS,
        blank=True,
        default='m',
        help_text='Book availability',
    )
    
    class Meta:
        ordering = ['due_back'] 
        
    def __str__(self):
        return f'{self.id} ({self.book.title})'