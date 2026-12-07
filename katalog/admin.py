from django.contrib import admin

from .models import Hudebnik, Pisen


class PisenInline(admin.TabularInline):
    model = Pisen
    extra = 1
    fields = ["nazev", "delka", "rok_vydani"]


@admin.register(Hudebnik)
class HudebnikAdmin(admin.ModelAdmin):
    list_display = ["jmeno", "zanr", "rok_zalozeni"]
    list_filter = ["zanr"]
    search_fields = ["jmeno"]
    inlines = [PisenInline]


@admin.register(Pisen)
class PisenAdmin(admin.ModelAdmin):
    list_display = ["nazev", "hudebnik", "delka_format", "rok_vydani"]
    list_filter = ["hudebnik"]
    search_fields = ["nazev"]
