from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import GameEvent
@api_view(["GET"])
def events_api(request):
    qs = GameEvent.objects.all()
    game = request.query_params.get("jogo")
    if game:
        qs = qs.filter(game_name__icontains=game)
    data = [{
        "id": e.id, "jogo": e.game_name, "data": e.date.isoformat(),
        "horario": e.time.strftime("%H:%M"), "local": e.location,
        "anfitriao": e.host.username, "minimo": e.min_players,
        "maximo": e.max_players, "participantes_incluindo_anfitriao": e.confirmed_count,
        "vagas": e.vacancies
    } for e in qs]
    return Response(data)
