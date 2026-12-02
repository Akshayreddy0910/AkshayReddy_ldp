from django.urls import path
from . import views

app_name = "polls"

urlpatterns = [
    path("", views.home, name="home"),
    path("index/", views.index, name="index"),
    path("about/", views.about, name="about"),
    path("time/", views.current_datetime, name="current_datetime"),
    path("question/<int:question_id>/", views.question_detail, name="question_detail"),
    path("topic/<slug:slug>/", views.topic_detail, name="topic_detail"),
    path("articles/<int:year>/<int:month>/<slug:slug>/", views.article, name="article"),
    path("reverse-demo/", views.reverse_demo, name="reverse_demo"),
]
