from django.urls import path
from . import views
urlpatterns = [
    path('',views.showData,name="home"),
    path('editEmp/<int:id>',views.editData,name="editEmp"),
    path('empdelet/<int:id>',views.deletEmp,name="deletEmp")
]