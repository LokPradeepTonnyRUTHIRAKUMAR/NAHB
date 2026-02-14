import requests
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Play

API_URL = "http://127.0.0.1:5000"


def story_list(request):
    res = requests.get(f"{API_URL}/stories?status=published")
    stories = res.json()
    return render(request, "game/story_list.html", {"stories": stories})


def start_story(request, story_id):
    res = requests.get(f"{API_URL}/stories/{story_id}/start")
    start_page_id = res.json()["start_page_id"]
    return redirect("play_page", page_id=start_page_id, story_id=story_id)


def play_page(request, page_id):
    story_id = request.GET.get("story_id")
    res = requests.get(f"{API_URL}/pages/{page_id}")
    page = res.json()

    if page["is_ending"]:
        if request.user.is_authenticated:
            Play.objects.create(
                user=request.user, story_id=story_id, ending_page_id=page_id
            )
        return render(request, "game/ending.html", {"page": page})

    return render(request, "game/play.html", {"page": page, "story_id": story_id})
