# Hudba – katalog hudebníků a jejich písní

Webová aplikace v Djangu pro evidenci hudebníků a jejich písní (vazba 1:n).
Projekt `hudba`, aplikace `katalog`, databáze SQLite.

## Spuštění

Potřebujete Python 3.10 nebo novější.

```bash
# 1. stáhnout projekt
git clone https://github.com/UZIVATEL/hudba.git
cd hudba

# 2. virtuální prostředí
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux / macOS:
source .venv/bin/activate

# 3. závislosti
pip install -r requirements.txt

# 4. databáze (vytvoří db.sqlite3 podle migrací)
python manage.py migrate

# 5. (volitelně) účet do administrace
python manage.py createsuperuser

# 6. spuštění
python manage.py runserver
```

Aplikace běží na <http://127.0.0.1:8000/>, administrace na <http://127.0.0.1:8000/admin/>.

## Co aplikace umí

- **Hudebníci** – seznam (jméno, žánr, počet písní), detail, přidání, úprava, smazání s potvrzením.
- **Písně** – spravují se z detailu hudebníka: přidání, úprava, smazání s potvrzením.
  Píseň jiného hudebníka, než je v URL, vrací 404.
- **Validace** – délka písně musí být kladná, rok vydání (i rok začátku kariéry) nesmí být v budoucnosti.
- **Administrace** – oba modely, u hudebníka inline tabulka jeho písní.
- **Bonusy** – vyhledávání podle jména a filtr podle žánru, celková délka písní
  (`aggregate` + `Sum`), oznámení po uložení a smazání (framework `messages`).

## Adresy

| Adresa | Jméno |
|---|---|
| `/` | `hudebnik_seznam` |
| `/hudebnici/novy/` | `hudebnik_novy` |
| `/hudebnici/<id>/` | `hudebnik_detail` |
| `/hudebnici/<id>/upravit/` | `hudebnik_upravit` |
| `/hudebnici/<id>/smazat/` | `hudebnik_smazat` |
| `/hudebnici/<id>/pisne/nova/` | `pisen_nova` |
| `/hudebnici/<id>/pisne/<id>/upravit/` | `pisen_upravit` |
| `/hudebnici/<id>/pisne/<id>/smazat/` | `pisen_smazat` |
