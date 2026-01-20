from django.db import models
from django.urls import reverse
class Recipe(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    ingredients = models.TextField(help_text='List ingredients, separated by commas or new lines')
    instructions = models.TextField()
    image = models.ImageField(upload_to='recipes/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['-created_at']
    def __str__(self): 
        return self.title
    def get_absolute_url(self):
        return reverse('recipes:recipe_detail', args=[str(self.id)])