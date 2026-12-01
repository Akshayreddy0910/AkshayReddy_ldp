from django.test import SimpleTestCase
from django.urls import reverse, resolve


class ViewsAndUrlsTests(SimpleTestCase):
    def test_home_page(self):
        response = self.client.get(reverse("polls:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Django Views, URLs and Templates")

    def test_index_page(self):
        response = self.client.get(reverse("polls:index"))
        self.assertEqual(response.status_code, 200)

    def test_about_page(self):
        self.assertEqual(self.client.get(reverse("polls:about")).status_code, 200)

    def test_datetime_page(self):
        self.assertEqual(self.client.get(reverse("polls:current_datetime")).status_code, 200)

    def test_integer_converter(self):
        response = self.client.get(reverse("polls:question_detail", kwargs={"question_id": 12}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "12")

    def test_unknown_question_returns_404(self):
        self.assertEqual(self.client.get("/polls/question/999/").status_code, 404)

    def test_slug_converter(self):
        response = self.client.get(reverse("polls:topic_detail", kwargs={"slug": "django-views"}))
        self.assertEqual(response.status_code, 200)

    def test_multiple_url_parameters(self):
        response = self.client.get(reverse("polls:article", kwargs={"year": 2025, "month": 12, "slug": "django-tutorial"}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "django-tutorial")

    def test_reverse_demo(self):
        self.assertEqual(self.client.get(reverse("polls:reverse_demo")).status_code, 200)

    def test_index_url_resolves(self):
        self.assertEqual(resolve("/polls/index/").url_name, "index")
