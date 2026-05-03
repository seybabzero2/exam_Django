from django.db import models

class News(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='news_images/', blank=True, null=True) # Додаємо поле для картинки
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Post(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()
    author = models.CharField(max_length=100)
    image = models.ImageField(upload_to='forum_images/', blank=True, null=True) # Поле для картинки
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Reply(models.Model):
    post = models.ForeignKey(Post, related_name='replies', on_delete=models.CASCADE)
    author = models.CharField(max_length=100)
    body = models.TextField()
    image = models.ImageField(upload_to='forum_replies/', blank=True, null=True) # Картинка у відповіді
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Відповідь від {self.author} на {self.post.title}"

class Metric(models.Model):
    player_name = models.CharField(max_length=100)
    score = models.IntegerField()
    matches_played = models.IntegerField()

    def __str__(self):
        return f"{self.player_name} - {self.score}"