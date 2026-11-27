# MLOps-Projekt

Verwende dieses Repository als **Template** für dein MLOps-Projekt. Du überführst ein Modell für die Fahrtdauer von Taxis aus einem Notebook in einen reproduzierbaren MLOps-Workflow. Du versionierst die Trainingsdaten mit DVC, verfolgst Runs mit MLflow nach, automatisierst das Training mit GitHub Actions, lieferst Vorhersagen über eine API und überwachst das System mit Evidently, Prometheus und Grafana.

Das Trainings-Notebook ist enthalten, damit du mit dem Modell aus der Monitoring-Lektion starten kannst. Halte dein Projekt klein und nutz Pull Requests in deinem eigenen Repository, um deine Arbeit nachzuverfolgen, auch wenn du allein arbeitest.

## Lernziele

Am Ende dieses Repositorys kannst du:

- Experimente aus dem Notebook in wiederverwendbaren Trainingscode überführen.
- das Retraining mit GitHub Actions automatisieren.
- Trainingsdaten und Modellartefakte mit DVC und MLflow versionieren.
- ein trainiertes Modell über eine API serven.
- Modellverhalten, Datenqualität und betriebliche Metriken mit einem Observability-Stack überwachen.

## Lernpfad

| Datei / Ordner | Beschreibung |
|---|---|
| [**Projektbeschreibung**](project-description.md) | Aufgabenstellung, Abgabe und empfohlene Meilensteine. |
| [**01 - ML-Modell trainieren**](01-train-ml-model.ipynb) | Mitgeliefertes Trainings-Notebook für die Taxidaten, das du in wiederverwendbaren Python-Code refaktorisierst. |

### Weitere Ordner und Dateien

| Datei / Ordner | Beschreibung |
|---|---|
| [**assets**](assets/) | Abbildungen, auf die das Repository verweist. |
| [**solution/README.md**](solution/README.md) | Optionaler Workflow der Musterlösung mit Iris, DVC, MLflow, FastAPI und Monitoring. |
| [**solution/src**](solution/src/) | Skripte für Datenaufbereitung, Training, API und Report der Musterlösung. |
| [**solution/monitoring**](solution/monitoring/) | Prometheus-Konfiguration und provisioniertes Grafana-Dashboard. |
| [**solution/docker-compose.yaml**](solution/docker-compose.yaml) | Der Stack der Musterlösung aus drei Services. |
| [**.github/workflows/reference-solution.yaml**](.github/workflows/reference-solution.yaml) | Vorhandener Workflow, der die Pipeline und die API der Musterlösung validiert. |
| [**pyproject.toml**](pyproject.toml) | Projektkonfiguration und Abhängigkeiten. |
| [**uv.lock**](uv.lock) | Lock-Datei für die Abhängigkeiten, die Notebook und Musterlösung gemeinsam nutzen. |

Das Start-Notebook stammt aus [mle-monitoring-in-ml](https://github.com/neuefische/mle-monitoring-in-ml/blob/2a805a98f7d6cf2266b291c0984c98f93bc6d9d3/01-train-ml-model.ipynb). Die Iris-Lösung veranschaulicht den betrieblichen Workflow; sie ersetzt nicht das Refactoring deines Taxi-Modells.

## Projektablauf

```mermaid
flowchart TD
    A["Trainingsdaten"] --> B["Versionierung mit DVC"]
    B --> C["Trainingsjob in GitHub Actions"]
    C --> D["Run-Tracking mit MLflow"]
    C --> E["Trainiertes Modellartefakt"]
    E --> F["Vorhersage-API"]
    F --> G["Prometheus-Metriken"]
    F --> H["Monitoring mit Evidently"]
    G --> I["Grafana-Dashboards"]
    H --> J["HTML-Drift-Report"]
```

## Lokale Daten-Services

Das Notebook nutzt einen lokalen MLflow-Tracking-Store mit SQLite. Die Musterlösung liefert über Docker Compose eine API, Prometheus und Grafana:

| Service | Lokale URL |
|---|---|
| MLflow-Oberfläche des Notebooks (wenn gestartet) | <http://127.0.0.1:5000> |
| Vorhersage-API der Musterlösung / Swagger UI | <http://127.0.0.1:8000/docs> |
| Scrape-Targets in Prometheus | <http://127.0.0.1:9090/targets> |
| Grafana | <http://127.0.0.1:3000> |

Die anfänglichen lokalen Zugangsdaten für Grafana sind `admin` / `admin`. Diese Services und Standard-Zugangsdaten sind zum lokalen Lernen gedacht, nicht für ein öffentliches Deployment. Folg [solution/README.md](solution/README.md), um den Stack der Musterlösung zu starten.

## Voraussetzungen

- **Docker Desktop**: nötig für den Monitoring-Stack der Musterlösung und um ein containerisiertes Projekt zu validieren. Folg der [Installationsanleitung](https://docs.docker.com/get-docker/), falls du es noch nicht hast. Stell sicher, dass es **installiert ist und läuft**, bevor du die Container startest.

## Setup

Verwende [uv](https://docs.astral.sh/uv/getting-started/installation/) 0.13.5 oder neuer
und Python 3.13.17 oder ein neueres Patch-Release von 3.13, wie in
[`.python-version`](.python-version) festgelegt.

Bau vorhandene Docker-Images nach diesem Update mit `--pull --no-cache` neu,
um ihre Systemzertifikate und Abhängigkeiten zu aktualisieren.

> [!NOTE]
> In allen Schritten ist Text in spitzen Klammern wie `<repo-name>` ein **Platzhalter**. Ersetze ihn samt den Klammern `< >` durch deinen eigenen Wert. Aus `cd <repo-name>` wird zum Beispiel `cd mle-mlops-project`.

### 1. Repository als Template verwenden

Klick auf GitHub auf **Use this template**.

Beim Erstellen des Repositorys:

- Leg dich selbst als **Owner** fest
- Wähl einen Namen für das Repository
- Deaktiviere **Include all branches**
- Klick auf **Create repository**

> [!IMPORTANT]
> Wenn du zu zweit oder in einer Gruppe arbeitest, erledigt nur **eine Person** diesen Schritt.

---

### 2. Collaborators hinzufügen (nur bei Paar- oder Gruppenarbeit)

Wenn du mit Teammitgliedern arbeitest:

1. Öffne das Repository auf GitHub
2. Geh zu **Settings → Collaborators**
3. Füg deine Teammitglieder als Collaborators hinzu
4. Teil den Link zum Repository mit deinem Team

Die Teammitglieder sollten die Einladung annehmen, bevor sie weitermachen.

---

### 3. Repository klonen

Kopier die SSH-URL über den Button **Code** auf GitHub und führ dann Folgendes aus:

```bash
git clone <copied-ssh-url>
```

Die kopierte SSH-URL hat die Form `git@github.com:<your-username>/<repo-name>.git`.

---

### 4. In den Projektordner wechseln und Abhängigkeiten installieren

Dieses Projekt nutzt Python 3.13. Der folgende Befehl installiert alle Abhängigkeiten und erstellt eine virtuelle Umgebung in `.venv/`.

```bash
cd <repo-name>
uv sync
```

Das Notebook und `solution/` nutzen diese Umgebung gemeinsam. Erstell in `solution/` keine weitere Umgebung.

---

### 5. Umgebungsdatei erstellen

Kopier das Template einmal:

```bash
cp .env.example .env
```

Behalte für das Taxi-Notebook die lokale Standard-Tracking-URI. Die Iris-Musterlösung verwaltet ihren eigenen Tracking-Store in `solution/mlflow.db`.

> [!CAUTION]
> Nimm `.env` nie in einen Commit auf. Git ignoriert die Datei, weil Umgebungsdateien oft Secrets enthalten. Nur `.env.example` mit Platzhalter- oder Standardwerten gehört ins Repository.

---

### 6. Repository in VS Code öffnen

> [!NOTE]
> Achte darauf, VS Code im Stammverzeichnis des Projekts zu öffnen, damit es die von `uv sync` erstellte Umgebung automatisch erkennt.

Starte VS Code im Stammverzeichnis des Projekts:

```bash
code .
```

Öffne dann [01-train-ml-model.ipynb](01-train-ml-model.ipynb) und wähl die von `uv sync` erstellte Python-Umgebung als Kernel aus.

Führ das Notebook im Stammverzeichnis des Projekts aus. Python-Befehle laufen über `uv run`, deshalb wird die Umgebung automatisch ausgewählt; eine manuelle Aktivierung ist nicht nötig.

## Quellen & weiterführende Literatur

- [DVC Pipelines](https://dvc.org/doc/user-guide/pipelines): Trainingseingaben versionieren und abhängige Stufen reproduzieren.
- [MLflow Model Registry Workflows](https://mlflow.org/docs/latest/ml/model-registry/workflow/): Modelle registrieren, Versionen verwalten und Aliasse zuweisen.
- [Evidently Reports](https://docs.evidentlyai.com/docs/library/report): Referenzdatensätze und aktuelle Datensätze vergleichen und Reports exportieren.
- [Prometheus Overview](https://prometheus.io/docs/introduction/overview/): Das Scraping von Metriken, Zeitreihen und PromQL-Abfragen verstehen.
- [Grafana Provisioning](https://grafana.com/docs/grafana/latest/administration/provisioning/): Datenquellen und Dashboards aus versionierten Dateien laden.
