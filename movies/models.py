from django.db import models
from django.contrib.auth.models import User


class Movie(models.Model):
    CATEGORY_CHOICES = [
        ("100/10", "100/10"),
        ("10/10", "10/10"),
        ("9/10", "9/10"),
        ("8/10", "8/10"),
        ("7/10", "7/10"),
        ("6/10", "6/10"),
        ("3/10", "3/10"),
    ]

    title = models.CharField(max_length=200, verbose_name="Название")
    director = models.CharField(max_length=150, verbose_name="Режиссёр")
    cast = models.CharField(max_length=300, verbose_name="Главные актёры")
    year = models.PositiveIntegerField(null=True, blank=True, verbose_name="Год")
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES, default="10/10")
    poster_url = models.URLField(max_length=500, blank=True, null=True, verbose_name="Обложка")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Фильм"
        verbose_name_plural = "Фильмы"


class UserMovieData(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(
        choices=[(i, str(i)) for i in range(1, 11)],
        null=True,
        blank=True,
        verbose_name="Оценка"
    )
    is_favorite = models.BooleanField(default=False, verbose_name="Избранное")
    watch_later = models.BooleanField(default=False, verbose_name="Смотреть позже")

    class Meta:
        unique_together = ('user', 'movie')