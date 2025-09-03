from django.db import models

# Create your models here.
class Conversation(models.Model):
    user = models.CharField(max_length=100)
    question = models.TextField()
    reposnse = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user}: {self.question[:30]}..."
