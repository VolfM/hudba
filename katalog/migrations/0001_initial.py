import django.core.validators
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Hudebnik",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("jmeno", models.CharField(max_length=200, verbose_name="jméno")),
                ("zanr", models.CharField(max_length=100, verbose_name="žánr")),
                ("rok_zalozeni", models.IntegerField(blank=True, null=True, verbose_name="rok začátku kariéry")),
                ("popis", models.TextField(blank=True, verbose_name="popis")),
            ],
            options={
                "verbose_name": "hudebník",
                "verbose_name_plural": "hudebníci",
                "ordering": ["jmeno"],
            },
        ),
        migrations.CreateModel(
            name="Pisen",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nazev", models.CharField(max_length=200, verbose_name="název")),
                ("delka", models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1)], verbose_name="délka v sekundách")),
                ("rok_vydani", models.IntegerField(blank=True, null=True, verbose_name="rok vydání")),
                ("hudebnik", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="pisne", to="katalog.hudebnik", verbose_name="hudebník")),
            ],
            options={
                "verbose_name": "píseň",
                "verbose_name_plural": "písně",
                "ordering": ["nazev"],
            },
        ),
    ]
