from django.db import models

class JobPost(models.Model):
    CATEGORY_CHOICES = (
        ('Result', 'Result'),
        ('Admit Card', 'Admit Card'),
        ('Latest Job', 'Latest Job'),
    )
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    department = models.CharField(max_length=100)
    last_date = models.DateField()
    apply_link = models.URLField()

    def __str__(self):
        return self.title