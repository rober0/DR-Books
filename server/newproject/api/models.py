from django.db import models
from django.utils.translation import gettext_lazy as _

class Book(models.Model):
    title = models.CharField(_(""), max_length=50)
    release_year = models.IntegerField(_(""))
    
    def __str__(self):
        return self.title