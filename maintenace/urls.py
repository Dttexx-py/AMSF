from django.urls import path
from . import views

urlpatterns = [
    path('',views.home, name = 'home'),
    path('add/',views.add_page,name='add_page'),
    path('contacts/',views.contacts,name="Contacts page"),
    path('add-airplane/',views.add_airplane,name='add_airplane'),
    path('add-part-from-page/',views.add_part_from_page,name='add_part_from_page'),
    path('add-part/<int:airplane_id>/',views.add_part,name='add_part'),
    path('start-all/<int:airplane_id>/',views.start_all,name='start_all'),
    path('stop-all/<int:airplane_id>/',views.stop_all,name='stop_all'),
    path('motion/<int:part_id>/',views.toggle_motion,name=''),
    path('delete/<int:part_id>/',views.delete_part, name='delete'),
    path('edit/<int:part_id>/', views.edit_part, name='edit'),
    path('serviced/<int:part_id>/',views.mark_serviced,name='serviced'),
    path('motion/<int:part_id>/',views.toggle_motion ,name='motion'),
    path('history/', views.history,name='history'),
]
