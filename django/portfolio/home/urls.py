from django.contrib import admin
from django.urls import path,include
from home import views

#DJANGO admin header customization
admin.site.site_header="Jazib Sultan"
admin.site.site_title="Welcome to Jazib's Dashboard"
admin.site.index_title="Welcome to this Portal"
urlpatterns=[
    path("admin/", admin.site.urls),
    path('', views.home, name='home'),
    path('contact', views.contact, name='contact'),
    path('about', views.about, name='about'),
    path('projects', views.projects, name='projects')
]