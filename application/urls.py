


from django.urls import path
from application import views


urlpatterns = [
    path('',views.home, name='home'),
    path('vue/',views.vue, name='vue'),
]
