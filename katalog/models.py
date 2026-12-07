from django.core.validators import MinValueValidator
from django.db import models


def format_delka(sekundy):
    """Převede počet sekund na text ve formátu m:ss, např. 215 -> '3:35'."""
    if sekundy is None:
        return ""
    minuty, zbytek = divmod(int(sekundy), 60)
    return f"{minuty}:{zbytek:02d}"


class Hudebnik(models.Model):
    jmeno = models.CharField("jméno", max_length=200)
    zanr = models.CharField("žánr", max_length=100)
    # Nepovinné, aby šlo vytvořit hudebníka jen se jménem a žánrem
    # (jako v ukázce: Hudebnik.objects.create(jmeno="Kabát", zanr="rock")).
    rok_zalozeni = models.IntegerField("rok začátku kariéry", null=True, blank=True)
    popis = models.TextField("popis", blank=True)

    class Meta:
        ordering = ["jmeno"]
        verbose_name = "hudebník"
        verbose_name_plural = "hudebníci"

    def __str__(self):
        return self.jmeno


class Pisen(models.Model):
    nazev = models.CharField("název", max_length=200)
    delka = models.PositiveIntegerField(
        "délka v sekundách",
        validators=[MinValueValidator(1)],
    )
    # Nepovinné kvůli ukázce: Pisen.objects.create(nazev=..., delka=215, hudebnik=h)
    rok_vydani = models.IntegerField("rok vydání", null=True, blank=True)
    hudebnik = models.ForeignKey(
        Hudebnik,
        on_delete=models.CASCADE,
        related_name="pisne",
        verbose_name="hudebník",
    )

    class Meta:
        ordering = ["nazev"]
        verbose_name = "píseň"
        verbose_name_plural = "písně"

    def __str__(self):
        return self.nazev

    def delka_format(self):
        """Délka písně ve formátu m:ss (215 -> '3:35')."""
        return format_delka(self.delka)

    delka_format.short_description = "délka"
