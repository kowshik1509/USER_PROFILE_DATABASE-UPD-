from django.urls import path
from .views import *
from . import views

urlpatterns = [
    path("auth/", AuthView.as_view()),

    path("app-master/", AppMasterView.as_view()),
    path("app-roles/", AppRolesView.as_view()),
    path("menu-master/", MenuMasterView.as_view()),
    path("menu-auth/", MenuAuthView.as_view()),
    path("data-auth/", DataAuthView.as_view()),
    path("user-master/", UserMasterView.as_view()),
    path("role-mapping/", RoleMappingView.as_view()),

    path("data-auth-id/", DataAuthIDView.as_view()),
    path("menu-auth-id/", MenuAuthIDView.as_view()),

    path('api1/', views.api1),
    path('api2/', views.api2),
    path('api3/', views.api3),

]