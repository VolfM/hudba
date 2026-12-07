from django.contrib import messages
from django.db.models import Count, Sum
from django.shortcuts import get_object_or_404, redirect, render

from .forms import HudebnikForm, PisenForm
from .models import Hudebnik, Pisen


# ---------------------------------------------------------------------------
# CRUD hudebníků
# ---------------------------------------------------------------------------

def hudebnik_seznam(request):
    hledat = request.GET.get("q", "").strip()
    zanr = request.GET.get("zanr", "").strip()

    # Počet písní spočítá databáze jedním dotazem (annotate + Count).
    hudebnici = Hudebnik.objects.annotate(pocet_pisni=Count("pisne"))
    if hledat:
        hudebnici = hudebnici.filter(jmeno__icontains=hledat)
    if zanr:
        hudebnici = hudebnici.filter(zanr=zanr)

    zanry = Hudebnik.objects.order_by("zanr").values_list("zanr", flat=True).distinct()

    return render(request, "katalog/hudebnik_seznam.html", {
        "hudebnici": hudebnici,
        "zanry": zanry,
        "hledat": hledat,
        "zanr": zanr,
        "filtruje_se": bool(hledat or zanr),
    })


def hudebnik_detail(request, pk):
    hudebnik = get_object_or_404(Hudebnik, pk=pk)
    # Celkovou délku sečte databáze (aggregate + Sum); bez písní vrátí None.
    celkova_delka = hudebnik.pisne.aggregate(celkem=Sum("delka"))["celkem"] or 0
    return render(request, "katalog/hudebnik_detail.html", {
        "hudebnik": hudebnik,
        "celkova_delka": celkova_delka,
    })


def hudebnik_novy(request):
    if request.method == "POST":
        form = HudebnikForm(request.POST)
        if form.is_valid():
            hudebnik = form.save()
            messages.success(request, f"Hudebník „{hudebnik}“ byl přidán.")
            return redirect("hudebnik_detail", pk=hudebnik.pk)
    else:
        form = HudebnikForm()
    return render(request, "katalog/hudebnik_form.html", {
        "form": form,
        "nadpis": "Nový hudebník",
    })


def hudebnik_upravit(request, pk):
    hudebnik = get_object_or_404(Hudebnik, pk=pk)
    # Nadpis z původního jména – nevalidní formulář mění objekt v paměti
    nadpis = f"Úprava hudebníka – {hudebnik}"
    if request.method == "POST":
        form = HudebnikForm(request.POST, instance=hudebnik)
        if form.is_valid():
            form.save()
            messages.success(request, f"Hudebník „{hudebnik}“ byl uložen.")
            return redirect("hudebnik_detail", pk=hudebnik.pk)
    else:
        form = HudebnikForm(instance=hudebnik)
    return render(request, "katalog/hudebnik_form.html", {
        "form": form,
        "nadpis": nadpis,
        "hudebnik": hudebnik,
    })


def hudebnik_smazat(request, pk):
    hudebnik = get_object_or_404(Hudebnik, pk=pk)
    if request.method == "POST":
        jmeno = str(hudebnik)
        hudebnik.delete()  # CASCADE smaže i jeho písně
        messages.success(request, f"Hudebník „{jmeno}“ byl smazán i se svými písněmi.")
        return redirect("hudebnik_seznam")
    return render(request, "katalog/hudebnik_smazat.html", {
        "hudebnik": hudebnik,
        "pocet_pisni": hudebnik.pisne.count(),
    })


# ---------------------------------------------------------------------------
# CRUD písní – vždy v kontextu jednoho hudebníka
# ---------------------------------------------------------------------------

def pisen_nova(request, hudebnik_id):
    hudebnik = get_object_or_404(Hudebnik, pk=hudebnik_id)
    if request.method == "POST":
        form = PisenForm(request.POST)
        if form.is_valid():
            pisen = form.save(commit=False)  # objekt zatím není v databázi
            pisen.hudebnik = hudebnik        # doplníme hudebníka z URL
            pisen.save()
            messages.success(request, f"Píseň „{pisen}“ byla přidána.")
            return redirect("hudebnik_detail", pk=hudebnik.pk)
    else:
        form = PisenForm()
    return render(request, "katalog/pisen_form.html", {
        "form": form,
        "hudebnik": hudebnik,
        "nadpis": f"Nová píseň – {hudebnik}",
    })


def pisen_upravit(request, hudebnik_id, pk):
    # Hledáme podle obou ID: cizí píseň přes adresu jiného hudebníka -> 404
    pisen = get_object_or_404(Pisen, pk=pk, hudebnik_id=hudebnik_id)
    hudebnik = pisen.hudebnik
    form = PisenForm(request.POST or None, instance=pisen)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, f"Píseň „{pisen}“ byla uložena.")
        return redirect("hudebnik_detail", pk=hudebnik.pk)
    return render(request, "katalog/pisen_form.html", {
        "form": form,
        "hudebnik": hudebnik,
        "nadpis": f"Úprava písně – {hudebnik}",
    })


def pisen_smazat(request, hudebnik_id, pk):
    pisen = get_object_or_404(Pisen, pk=pk, hudebnik_id=hudebnik_id)
    hudebnik = pisen.hudebnik
    if request.method == "POST":
        nazev = str(pisen)
        pisen.delete()
        messages.success(request, f"Píseň „{nazev}“ byla smazána.")
        return redirect("hudebnik_detail", pk=hudebnik.pk)
    return render(request, "katalog/pisen_smazat.html", {
        "pisen": pisen,
        "hudebnik": hudebnik,
    })
