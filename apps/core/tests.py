from django.test import TestCase
from apps.core.models import Post, Reply

class ForumTests(TestCase):
    def setUp(self):
        self.post = Post.objects.create(
            title="Тестовий баг",
            body="Я провалився під текстури",
            author="tester_dude"
        )
        self.reply = Reply.objects.create(
            post=self.post,
            author="admin",
            body="Виправимо в наступному патчі"
        )

    def test_post_creation(self):
        self.assertEqual(self.post.title, "Тестовий баг")
        self.assertEqual(self.post.author, "tester_dude")

    def test_reply_creation(self):
        self.assertEqual(self.reply.post, self.post)
        self.assertEqual(self.reply.author, "admin")
        self.assertEqual(self.post.replies.count(), 1)