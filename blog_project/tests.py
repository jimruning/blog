from django.test import TestCase
from django.urls import reverse
from .models import Post, Category, Tag


class PostModelTests(TestCase):
    def test_post_creation(self):
        """
        测试 Post 模型是否可以被成功创建。
        """
        category = Category.objects.create(name="测试分类")
        post = Post.objects.create(
            title="一个测试帖子",
            content="一些测试内容。",
            category=category
        )
        self.assertEqual(str(post), "一个测试帖子")


class PostViewTests(TestCase):
    def setUp(self):
        """
        为视图测试准备一个测试用的帖子。
        """
        self.category = Category.objects.create(name="Django")
        self.post = Post.objects.create(
            title="用于视图的测试帖子",
            content="用于视图测试的内容。",
            category=self.category
        )

    def test_index_view(self):
        """
        测试首页视图的状态码和内容。
        """
        response = self.client.get(reverse('posts:index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "用于视图的测试帖子")
        self.assertTemplateUsed(response, 'posts/index.html')

    def test_post_detail_view(self):
        """
        测试帖子详情页视图的状态码和内容。
        """
        response = self.client.get(reverse('posts:post_detail', args=(self.post.id,)))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "用于视图的测试帖子")
        self.assertTemplateUsed(response, 'posts/detail.html')