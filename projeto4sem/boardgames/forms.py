from django import forms
from .models import GameEvent
class EventForm(forms.ModelForm):
    class Meta:
        model = GameEvent
        fields = ["game_name", "date", "time", "location", "min_players", "max_players", "notes"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"}), "time": forms.TimeInput(attrs={"type": "time"})}
    def clean(self):
        data = super().clean()
        mn, mx = data.get("min_players"), data.get("max_players")
        if mn and mx and mn > mx:
            raise forms.ValidationError("O mínimo não pode ser maior que o máximo.")
        if mx and mx < 1:
            raise forms.ValidationError("O máximo deve incluir ao menos o anfitrião.")
        return data
