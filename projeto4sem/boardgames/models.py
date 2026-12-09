from datetime import datetime
from django.conf import settings
from django.db import models
from django.utils import timezone

class GameEvent(models.Model):
    host = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="hosted_events")
    game_name = models.CharField("Jogo", max_length=120)
    date = models.DateField("Data")
    time = models.TimeField("Horário")
    location = models.CharField("Local", max_length=200)
    min_players = models.PositiveIntegerField("Mínimo de jogadores", default=2)
    max_players = models.PositiveIntegerField("Máximo de jogadores", default=4)
    notes = models.TextField("Observações", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["date", "time"]

    def __str__(self):
        return f"{self.game_name} - {self.date} {self.time}"

    @property
    def confirmed_count(self):
        # Host counts as a player.
        return 1 + self.registrations.filter(waiting=False).count()

    @property
    def vacancies(self):
        return max(0, self.max_players - self.confirmed_count)

    @property
    def is_full(self):
        return self.confirmed_count >= self.max_players

    def within_edit_window(self):
        start = timezone.make_aware(datetime.combine(self.date, self.time))
        return (start - timezone.now()).total_seconds() >= 12 * 3600

class Registration(models.Model):
    event = models.ForeignKey(GameEvent, on_delete=models.CASCADE, related_name="registrations")
    member = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="game_registrations")
    waiting = models.BooleanField(default=False)
    present = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    penalty_points = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ("event", "member")
        ordering = ["created_at"]

    def __str__(self):
        return f"{self.member} - {self.event}"
