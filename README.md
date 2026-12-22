# Academic Management System (Django)

Ein webbasiertes Verwaltungssystem zur Organisation von Studierenden, Kursen, Noten und Wohnheimen – entwickelt mit **Python** und **Django**.

## Über das Projekt
Dieses Projekt dient als Portfolio-Anwendung im Rahmen meiner Bewerbung für eine **Ausbildung im IT-Bereich (Fachinformatiker/in für Anwendungsentwicklung)**. Es zeigt den Aufbau einer modularen Django-Architektur mit mehreren Apps, Benutzerrollen und Datenbankrelationen.

## Hauptfunktionen
* **Benutzer- & Rollenverwaltung (`accounts`)**: Login-System und unterschiedliche Dashboards für Administratoren, Lehrkräfte und Studierende.
* **Studienverwaltung (`scolarite`)**: Verwaltung von Modulen, Noten, Studierendenlisten und Leistungsnachweisen (Transcripts).
* **Studierenden- & Wohnheimverwaltung (`students`, `residences`, `universities`)**: Datenmodelle für Universitäten, Wohnheime, Zimmer, Verträge, Zahlungen, Wartungsanfragen und Beschwerden.
* **Legacy-Modul (`legacy_housing`)**: Archivierte Ausgangskonfiguration des ursprünglichen Wohnheim-Moduls.

## Verwendete Technologien
* **Backend**: Python, Django
* **Frontend**: HTML5, CSS3, Django Templates
* **Datenbank**: SQLite (Entwicklungsumgebung)
* **Versionskontrolle**: Git & GitHub

## Projektstruktur
academic-management-system/
├── accounts/          # Authentifizierung, Rollen & Signale
├── config/            # Hauptkonfiguration (settings, urls, wsgi/asgi)
├── legacy_housing/    # Archivierte ursprüngliche Wohnheim-Konfiguration
├── residences/        # Verwaltung von Wohnheimen, Gebäuden & Zimmern
├── scolarite/         # Module, Noten, Dashboards & Transcripts
├── students/          # Studierendenverwaltung, Verträge & Zahlungen
├── templates/         # Zentrale HTML-Templates
├── universities/      # Universitätsdaten
└── manage.py

## Lokale Installation & Ausführung

1. **Repository klonen**
   git clone https://github.com/KaToyZu/academic-management-system.git
   cd academic-management-system

2. **Virtuelle Umgebung erstellen und aktivieren**
   python -m venv env
   # Windows (PowerShell):
   .\env\Scripts\Activate.ps1
   # macOS / Linux:
   source env/bin/activate

3. **Abhängigkeiten installieren**
   pip install -r requirements.txt
   (Falls keine requirements.txt vorhanden ist: pip install django)

4. **Datenbankmigrationen ausführen & Server starten**
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver

   Danach im Browser http://127.0.0.1:8000 öffnen.

## Geplante Erweiterungen
* Live-Deployment (z. B. über PythonAnywhere oder Render)
* Ausbau automatisierter Tests (tests.py)
* Vollständige Reproduzierbarkeit über requirements.txt
