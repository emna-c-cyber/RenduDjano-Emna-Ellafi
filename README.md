# GestionCabinetMedical — Étude de cas Models (Django 5.2 / Python 3.12)

Gestion des rendez-vous d'un cabinet médical : modèles, migrations, base de données et back-office (admin).

## Lancer le projet

```bash
python3.12 -m venv env            # (déjà créé ici : dossier env/)
source env/bin/activate           # Windows : env\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations AccountApp AppointmentApp
python manage.py migrate
python manage.py seed_demo        # données de démonstration (facultatif)
python manage.py createsuperuser
python manage.py runserver        # http://127.0.0.1:8000/admin/
python manage.py test             # 18 tests
```

## Structure
- `AccountApp/models.py` : `User` (AbstractUser), `Specialty`, `Doctor(User)`, `Patient(User)`
- `AppointmentApp/models.py` : `Appointment` (+ `Status(TextChoices)`)
- `settings.py` : `AUTH_USER_MODEL`, `MEDIA_URL/MEDIA_ROOT`, base SQLite nommée d'après la classe (`CLASS_NAME`)

## Base de données
Le fichier SQLite s'appelle `<CLASS_NAME>.sqlite3` (`4TWIN1.sqlite3` par défaut).
Changer `CLASS_NAME` dans `settings.py` pour mettre le nom de votre classe, puis relancer `migrate`.
