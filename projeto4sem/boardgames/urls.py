from django.urls import path
from . import views
urlpatterns = [
    path("", views.event_list, name="eventos"),
    path("eventos/novo/", views.event_create, name="event_create"),
    path("eventos/<int:event_id>/", views.event_detail, name="event_detail"),
    path("eventos/<int:event_id>/editar/", views.event_edit, name="event_edit"),
    path("eventos/<int:event_id>/excluir/", views.event_delete, name="event_delete"),
    path("eventos/<int:event_id>/inscrever/", views.register, name="register"),
    path("eventos/<int:event_id>/cancelar/", views.unregister, name="unregister"),
    path("eventos/<int:event_id>/presenca/<int:registration_id>/", views.mark_presence, name="presence"),
    path("relatorio/", views.report, name="report"),
    path("jogos/", views.game_lookup, name="game_lookup"),
]
