from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseNotFound
from .data import STORE
from django.urls import reverse


def home(request):
    """Home page: shows overview and latest news."""
    latest = STORE.latest_news(limit=5)
    profiles = STORE.list_profiles()
    return render(request, 'home.html', {
        'latest_news': latest,
        'profiles': profiles,
    })


def profiles_list(request):
    """Profiles page: table of bloggers with links to detail pages."""
    profiles = STORE.list_profiles()
    return render(request, 'profiles.html', {'profiles': profiles})


def profile_detail(request, slug=None, id=None):
    """Detail view: supports both slug (pretty URL) and numeric id."""
    profile = None
    if slug:
        profile = STORE.get_profile_by_slug(slug)
    elif id:
        profile = STORE.get_profile_by_id(id)

    if not profile:
        # Return 404 so project's handler404 is used
        return custom_404(request, exception=None)

    return render(request, 'profile_detail.html', {'profile': profile})


# def news_redirect(request):
#     return redirect ('bloggers:news')



def news_page(request):
    """If we want a separate news page (but we also implement redirect above).
    We'll show news here — but the urls can choose to redirect instead.
    """
    news = STORE.list_news()
    return render(request, 'news.html', {'news': news})


def custom_404(request, exception=None):
    # Render a user-friendly 404 page with status 404
    return render(request, '404.html', status=404)

