from django.db import models
from django.contrib.auth.models import User



class ConstructionCompany(models.Model):
    name = models.CharField(max_length=200, verbose_name='Nomi')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Qurulish Companiyasi'
        verbose_name_plural = 'Qurilish companiyalari'


class Building(models.Model):
    name = models.CharField(max_length=200, verbose_name='Nomi')
    description = models.TextField(verbose_name='Tavsif')
    adress = models.TextField('Joylashgan manzili')
    phone = models.CharField(max_length=13, verbose_name='Telefon nomer')
    constructioncompany = models.ForeignKey(ConstructionCompany, on_delete=models.CASCADE, verbose_name='Categoriya')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Bino'
        verbose_name_plural = 'Binolar'


class Comment(models.Model):
    text = models.TextField(blank=True, null=True, verbose_name='Comentariya')
    created = models.DateTimeField(auto_now_add=True)
    building = models.ForeignKey(Building, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.text
    
    class Meta:
        verbose_name = 'Commentariya'
        verbose_name_plural = 'Commentariyalar'

