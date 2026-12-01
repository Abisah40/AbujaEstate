from django.urls import path
from .views import ListTeamMember,CreateTeamMember,UpdateTeamMember,DeleteTeamMember

urlpatterns = [
    path('list-team-member/',ListTeamMember.as_view(),name='list-team-member'),
    path('create-team-member/',CreateTeamMember.as_view(),name='create-team-member'),
    path('update-team-member/<int:pk>/',UpdateTeamMember.as_view(),name='update-team-member'),
    path('delete-team-member/<int:pk>/',DeleteTeamMember.as_view(),name='delete-team-member'),
]