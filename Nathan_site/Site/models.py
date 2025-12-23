from django.db import models

class Projet(models.Model):
     titre = models.CharField(max_length=200)
     description = models.TextField()
     image = models.ImageField(upload_to='projects/', blank=True, null=True)
     technologies = models.CharField(max_length=255)
     date_creation = models.DateField(auto_now_add=True)
     lien_github = models.URLField(max_length=200, blank=True)
     lien_demo = models.URLField(max_length=200, blank=True)
     
     def __str__(self):
          return self.titre
     