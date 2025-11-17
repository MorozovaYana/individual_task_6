from django.urls import path, re_path
from . import views

app_name = 'bloggers'

urlpatterns = [
# priority: home is first
path('', views.home, name='home'),

# profiles list
path('profiles/', views.profiles_list, name='profiles_list'),

# more complex URL patterns using re_path (slug) — placed BEFORE numeric id route
# This demonstrates use of regular expressions and priority ordering
re_path(r'^profiles/(?P<slug>[-\w]+)/$', views.profile_detail, name='profile_detail_slug'),

# numeric id based detail route (lower priority)
re_path(r'^profiles/id/(?P<id>\d+)/$', views.profile_detail, name='profile_detail_id'),

# news route — here we redirect to home
path('news/', views.news_redirect, name='news_redirect'),

# optional: separate news page (if you prefer to show news at /news/ instead of redirect)
# if you want this to be active, swap the two lines above: comment news_redirect and uncomment next:
# path('news/', views.news_page, name='news_page'),
]
