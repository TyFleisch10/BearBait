from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('article/<int:pk>/', views.article_detail, name='article_detail'),
    path('rangers-report/', views.rangers_report, name='rangers_report'),
    path('troubadour-journal/', views.troubadour_journal, name='troubadour_journal'),
    path('articles/', views.article_list, name='article_list'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('rangers-report/all/', views.rangers_list, name='rangers_list'),
    path('rangers-report/<int:pk>/', views.rangers_detail, name='rangers_detail'),
    path('troubadour-journal/all/', views.troubadour_list, name='troubadour_list'),
    path('troubadour-journal/<int:pk>/', views.troubadour_detail, name='troubadour_detail'),
    path('old-ephraim/', views.old_ephraim_list, name='old_ephraim'),
    path('old-ephraim/<int:pk>/', views.ephraim_detail, name='ephraim_detail'),

]