from django.urls import path
from . import views

app_name = "polls"
urlpatterns = [
    path("", views.home, name="home"),
    path("index/", views.index, name="index"),
    path("about/", views.about, name="about"),
    path("time/", views.current_datetime, name="current_datetime"),
    path(
        "question/<int:question_id>/",
        views.question_detail,
        name="question_detail"
    ),
    path(
        "topic/<slug:slug>/",
        views.topic_detail,
        name="topic_detail"
    ),
    path(
        "articles/<int:year>/<int:month>/<slug:slug>/",
        views.article,
        name="article"
    ),
    path("reverse-demo/", views.reverse_demo, name="reverse_demo"),
    path("students/json/", views.students_json, name="students_json"),
    path(
        "students/json-selected/",
        views.students_json_selected,
        name="students_json_selected"
    ),
    path("students/xml/", views.students_xml, name="students_xml"),
    path("courses/json/", views.courses_json, name="courses_json"),
]
