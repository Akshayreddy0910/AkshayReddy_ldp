from datetime import datetime
from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.urls import reverse
from .constants import (
    PAGE_TITLE,
    STUDENT_NAME,
    TOPICS,
    ARTICLE_YEAR,
    ARTICLE_MONTH,
    ARTICLE_SLUG,
    DEFAULT_QUESTION_ID,
    ERROR_QUESTION_ID,
    INDEX_MESSAGE,
    ERROR_MESSAGE,
    TOPIC_MESSAGE,
    DATETIME_HEADING,
    REVERSE_MESSAGE,
)
from .models import Student, Course
from .serialization_utils import serialize_data

def home(request):
    context = {
        "page_title": PAGE_TITLE,
        "student_name": STUDENT_NAME,
        "topics": TOPICS,
        "current_time": datetime.now(),
        "article_year": ARTICLE_YEAR,
        "article_month": ARTICLE_MONTH,
        "article_slug": ARTICLE_SLUG,
    }

    return render(request, "polls/home.html", context)

def index(request):
    return HttpResponse(INDEX_MESSAGE)

def about(request):
    return render(request, "polls/about.html")

def current_datetime(request):
    response = (
        f"<h1>{DATETIME_HEADING}</h1>"
        f"<p>{datetime.now()}</p>"
    )

    return HttpResponse(response)

def question_detail(request, question_id):
    if question_id == ERROR_QUESTION_ID:
        raise Http404(ERROR_MESSAGE)

    return render(
        request,
        "polls/detail.html",
        {"question_id": question_id}
    )

def topic_detail(request, slug):
    return HttpResponse(TOPIC_MESSAGE.format(slug))

def article(request, year, month, slug):
    context = {
        "year": year,
        "month": month,
        "slug": slug,
    }

    return render(request, "polls/article.html", context)

def reverse_demo(request):
    generated_url = reverse(
        "polls:question_detail",
        kwargs={"question_id": DEFAULT_QUESTION_ID}
    )

    return HttpResponse(
        REVERSE_MESSAGE.format(generated_url)
    )



def students_json(request):
    data = serialize_data(Student.objects.all())

    return HttpResponse(
        data,
        content_type="application/json"
    )

def students_json_selected(request):
    data = serialize_data(
        Student.objects.all(),
        fields=["full_name", "email", "age"]
    )

    return HttpResponse(
        data,
        content_type="application/json"
    )

def students_xml(request):
    data = serialize_data(
        Student.objects.all(),
        output_format="xml"
    )

    return HttpResponse(
        data,
        content_type="application/xml"
    )

def courses_json(request):
    data = serialize_data(Course.objects.all())

    return HttpResponse(
        data,
        content_type="application/json"
    )