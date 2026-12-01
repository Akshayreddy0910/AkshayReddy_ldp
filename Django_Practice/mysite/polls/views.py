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
)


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
    return HttpResponse(
        f"<h1>Current date and time</h1><p>{datetime.now()}</p>"
    )


def question_detail(request, question_id):
    if question_id == ERROR_QUESTION_ID:
        raise Http404(ERROR_MESSAGE)

    return render(
        request,
        "polls/detail.html",
        {"question_id": question_id}
    )


def topic_detail(request, slug):
    return HttpResponse(f"Topic slug received: {slug}")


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
        f"URL generated with reverse(): {generated_url}"
    )