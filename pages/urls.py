from django.urls import path
from .views import home

urlpatterns = [
    path('', home, name='home'),  # هذا يربط الصفحة الرئيسية بلعبة حجر ورقة مقص
]









# from django.urls import path
# from.import views

# urlpatterns =[
#     path('',views.home,name='home'),
# ]