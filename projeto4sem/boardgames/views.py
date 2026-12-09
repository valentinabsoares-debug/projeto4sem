from datetime import datetime, timedelta
import requests
import xml.etree.ElementTree as ET
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.dateparse import parse_date
from django.views.decorators.http import require_POST
from .forms import EventForm
from .models import GameEvent, Registration

@login_required
def event_list(request):
    q = request.GET.get("q", "").strip()
    events = GameEvent.objects.all()
    if q:
        events = events.filter(Q(game_name__icontains=q) | Q(location__icontains=q))
    return render(request, "events.html", {"events": events, "q": q})

@login_required
def event_create(request):
    form = EventForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        event = form.save(commit=False)
        event.host = request.user
        event.save()
        messages.success(request, "Evento criado.")
        return redirect("event_detail", event_id=event.id)
    return render(request, "event_form.html", {"form": form, "title": "Criar evento"})

@login_required
def event_detail(request, event_id):
    event = get_object_or_404(GameEvent, pk=event_id)
    registration = event.registrations.filter(member=request.user).first()
    queue = event.registrations.filter(waiting=True)
    return render(request, "event_detail.html", {"event": event, "registration": registration, "queue": queue})

@login_required
def event_edit(request, event_id):
    event = get_object_or_404(GameEvent, pk=event_id, host=request.user)
    if not event.within_edit_window():
        messages.error(request, "Edição bloqueada nas últimas 12 horas.")
        return redirect("event_detail", event_id=event.id)
    form = EventForm(request.POST or None, instance=event)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Evento atualizado.")
        return redirect("event_detail", event_id=event.id)
    return render(request, "event_form.html", {"form": form, "title": "Editar evento"})

@login_required
@require_POST
def event_delete(request, event_id):
    event = get_object_or_404(GameEvent, pk=event_id, host=request.user)
    if not event.within_edit_window():
        messages.error(request, "Exclusão bloqueada nas últimas 12 horas.")
    else:
        event.delete()
        messages.success(request, "Evento excluído.")
    return redirect("eventos")

@login_required
@require_POST
def register(request, event_id):
    event = get_object_or_404(GameEvent, pk=event_id)
    if event.host_id == request.user.id:
        messages.info(request, "Você já conta como participante por ser anfitrião.")
        return redirect("event_detail", event_id=event.id)
    if Registration.objects.filter(event__date=event.date, event__time=event.time, member=request.user, waiting=False).exists():
        messages.error(request, "Você já está inscrito em outro evento nesse horário.")
        return redirect("event_detail", event_id=event.id)
    existing = Registration.objects.filter(event=event, member=request.user).first()
    if existing:
        messages.info(request, "Você já possui inscrição ou está na lista de espera.")
        return redirect("event_detail", event_id=event.id)
    waiting = event.is_full
    Registration.objects.create(event=event, member=request.user, waiting=waiting)
    messages.success(request, "Você entrou na lista de espera." if waiting else "Inscrição confirmada.")
    return redirect("event_detail", event_id=event.id)

@login_required
@require_POST
def unregister(request, event_id):
    event = get_object_or_404(GameEvent, pk=event_id)
    reg = get_object_or_404(Registration, event=event, member=request.user)
    was_confirmed = not reg.waiting
    reg.delete()
    if was_confirmed:
        next_reg = event.registrations.filter(waiting=True).order_by("-penalty_points", "created_at").first()
        if next_reg:
            next_reg.waiting = False
            next_reg.save(update_fields=["waiting"])
            messages.info(request, f"{next_reg.member} foi promovido da lista de espera.")
    messages.success(request, "Inscrição cancelada.")
    return redirect("event_detail", event_id=event.id)

@login_required
@require_POST
def mark_presence(request, event_id, registration_id):
    event = get_object_or_404(GameEvent, pk=event_id, host=request.user)
    reg = get_object_or_404(Registration, pk=registration_id, event=event, waiting=False)
    reg.present = not reg.present
    reg.save(update_fields=["present"])
    return redirect("event_detail", event_id=event.id)

@login_required
def report(request):
    events = GameEvent.objects.filter(host=request.user)
    return render(request, "report.html", {"events": events})

@login_required
def game_lookup(request):
    q = request.GET.get("q", "").strip()
    results, error = [], ""
    if q:
        try:
            response = requests.get("https://boardgamegeek.com/xmlapi2/search", params={"query": q, "type": "boardgame"}, timeout=6)
            response.raise_for_status()
            root = ET.fromstring(response.content)
            results = [{"id": item.get("id"), "name": (item.find("name").get("value") if item.find("name") is not None else "Sem nome"),
                        "year": (item.find("yearpublished").get("value") if item.find("yearpublished") is not None else "")}
                       for item in root.findall("item")[:10]]
        except Exception:
            error = "API externa indisponível no momento. Tente novamente."
    return render(request, "games.html", {"q": q, "results": results, "error": error})

