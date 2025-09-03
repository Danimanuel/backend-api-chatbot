from django.db import models

# Create your models here.

class Message(models.Model):
    user = models.CharField(max_length=100, default="anon")
    text = models.TextField()
    response = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
     return f"Pergunta: {self.query} | Data: {self.created_at.strftime('%d/%m/%Y %H:%M')}"
