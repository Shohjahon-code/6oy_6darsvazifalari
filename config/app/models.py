from django.db import models

# Create your models here.

class ServiseCategory(models.Model):
    title = models.CharField(max_length=100)
    description = models.CharField(null=True, blank=True)

    def __str__(self):
        return self.title
    
    def __repr__(self):
        return f"{self.pk} {self.title}"
    
class Mechanic(models.Model):
    full_name = models.CharField(max_length=100)
    experience_year = models.IntegerField()
    phone = models.CharField(max_length=13)
    photo = models.ImageField(upload_to="images/")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.full_name
    
    def __repr__(self):
        return f"{self.pk} {self.full_name}"
    
class Servise(models.Model):
    title = models.CharField(max_length=100)
    description = models.CharField(null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.DurationField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_available = models.BooleanField(default=True)
    category = models.ForeignKey(ServiseCategory, on_delete=models.CASCADE)
    mechanic = models.ForeignKey(Mechanic, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
    
    def __repr__(self):
        return f"{self.pk} {self.title}"
    







