from .views import CreateBoardMember,UpdateBoardMember,DeleteBoardMember,ListBoardMember
from django.urls import path

urlpatterns = [
    path('create-board-member/',CreateBoardMember.as_view(),name='create-board-member'),
    path('list-board-member/',ListBoardMember.as_view(),name='list-board-member'),
    path('update-board-member/<int:pk>/',UpdateBoardMember.as_view(),name='update-board-member'),
    path('delete-board-member/<int:pk>/',DeleteBoardMember.as_view(),name='delete-board-member'),
]