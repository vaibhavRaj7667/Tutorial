from django.db import models
from django.utils import timezone
from django.utils.text import slugify


class TutorialCategory(models.Model):
    tutorial_category = models.CharField(max_length=255)
    category_summary = models.CharField(max_length=255)
    category_slug = models.SlugField(max_length=255, unique=True)

    class Meta:
        verbose_name_plural = "Categories"

    def save(self, *args, **kwargs):
        if not self.category_slug:
            self.category_slug = slugify(self.tutorial_category)
        return super().save(*args, **kwargs)

    def __str__(self):
        return self.tutorial_category


class TutorialSeries(models.Model):
    tutorial_series = models.CharField(max_length=255)
    tutorial_category = models.ForeignKey(TutorialCategory, on_delete=models.CASCADE)
    series_summary = models.CharField(max_length=255)

    class Meta:
        verbose_name_plural = "Series"

    def __str__(self):
        return self.tutorial_series


class Tutorial(models.Model):
    tutorial_title = models.CharField(max_length=255)
    tutorial_content = models.TextField()
    # tutorial_published = models.DateTimeField("date published")  # auto sets when created
    tutorial_published = models.DateTimeField(default=timezone.now)
    tutorial_series = models.ForeignKey(TutorialSeries, on_delete=models.CASCADE,null=True, blank=True)
    tutorial_slug = models.CharField(max_length=200, unique=True, null=True)

    def __str__(self):
        return self.tutorial_title
