from django.db import models
from django.contrib.auth.models import User

STATUS_CHOICE =  [
    (1, 'Pending'),
    (2, 'Completed'),
    (3, 'Overdue')
]
class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    desc = models.TextField()
    due_date = models.DateField()
    status = models.IntegerField(choices=STATUS_CHOICE)
    created_at = models.DateTimeField(auto_now_add=True)
