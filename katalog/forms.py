from django import forms
from django.utils import timezone

from .models import Hudebnik, Pisen


class BootstrapMixin:
    """Přidá všem polím CSS třídu Bootstrapu a chybným polím třídu is-invalid."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for pole in self.fields.values():
            pole.widget.attrs["class"] = "form-control"

    def full_clean(self):
        super().full_clean()
        for nazev in self.errors:
            if nazev in self.fields:
                self.fields[nazev].widget.attrs["class"] += " is-invalid"


def zkontroluj_rok(rok):
    """Rok nesmí být v budoucnosti."""
    if rok is not None and rok > timezone.localdate().year:
        raise forms.ValidationError("Rok nesmí být v budoucnosti.")
    return rok


class HudebnikForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Hudebnik
        fields = ["jmeno", "zanr", "rok_zalozeni", "popis"]
        widgets = {
            "popis": forms.Textarea(attrs={"rows": 5}),
        }

    def clean_rok_zalozeni(self):
        return zkontroluj_rok(self.cleaned_data.get("rok_zalozeni"))


class PisenForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Pisen
        fields = ["nazev", "delka", "rok_vydani"]  # bez "hudebnik" – určí ho URL

    def clean_delka(self):
        delka = self.cleaned_data.get("delka")
        if delka is not None and delka <= 0:
            raise forms.ValidationError("Délka musí být kladné číslo (v sekundách).")
        return delka

    def clean_rok_vydani(self):
        return zkontroluj_rok(self.cleaned_data.get("rok_vydani"))
