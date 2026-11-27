# Musterlösung

Dieser Ordner enthält eine kleine Musterlösung für das MLOps-Projekt. Sie veranschaulicht den Workflow mit dem eingebauten Iris-Datensatz von scikit-learn; die Projektaufgabe nutzt das Taxi-Notebook unter [../01-train-ml-model.ipynb](../01-train-ml-model.ipynb).

## Lernpfad

Wenn du diese Lösung liest, um das Projekt von Anfang bis Ende zu verstehen, halte dich an diese Reihenfolge:

1. Führ `uv run --directory solution dvc repro` aus, um den Datensatz zu erstellen und das Modell zu trainieren.
2. Sieh dir `src/train.py` und `reports/train_metrics.json` an, um den Code mit den Metriken in Verbindung zu bringen.
3. Führ die API aus und sende ein paar Vorhersage-Requests.
4. Öffne Prometheus und Grafana, um betriebliche Metriken zu untersuchen.
5. Erzeug den Evidently-Report, um Request-Daten mit Referenzdaten zu vergleichen.

```mermaid
flowchart TD
  A["Iris-Quelldaten"] --> B["uv run dvc repro"]
  B --> C["prepare_data.py"]
  B --> D["train.py"]
  D --> E["models/model.joblib"]
  D --> F["reports/train_metrics.json"]
  E --> G["FastAPI /predict"]
  G --> H["Prometheus /metrics"]
  H --> I["Grafana-Dashboard"]
  G --> J["monitoring/requests.csv"]
  J --> K["Evidently-Report"]
```

## Ordnerstruktur

```text
solution/
├── .dvc/
├── data/
├── models/
├── monitoring/
├── reports/
├── src/
├── docker-compose.yaml
├── dvc.yaml
└── Dockerfile
```

## Setup

Folg zuerst der [Setup-Anleitung](../README.md#setup) des Repositorys. Die Lösung nutzt Python 3.13 sowie [pyproject.toml](../pyproject.toml) und [uv.lock](../uv.lock) im Stammverzeichnis; sie braucht keine zweite Umgebung und keine zweite Datei für Abhängigkeiten.

Führ jeden Befehl unten im **Stammverzeichnis des Repositorys** aus, nicht in `solution/`. `uv run --directory solution` wechselt für diesen Befehl das Arbeitsverzeichnis und verwendet dabei die `.venv/` im Stammverzeichnis wieder.

## Gesamten Ablauf ausführen

### 1. Daten vorbereiten und Modell trainieren

```bash
uv run --directory solution dvc repro
```

Dieser Befehl:

- erstellt `data/raw/iris.csv`,
- trainiert das Modell,
- schreibt `models/model.joblib`,
- speichert die Metriken in `reports/train_metrics.json`,
- protokolliert Artefakte und Metriken in den lokalen Tracking-Dateien von MLflow in `mlflow.db` und `mlartifacts/`.

### 2. API starten

```bash
uv run --directory solution uvicorn src.api:app --reload --port 8000
```

Öffne diese Endpoints:

- API-Doku: <http://127.0.0.1:8000/docs>
- Healthcheck: <http://127.0.0.1:8000/health>
- Prometheus-Metriken: <http://127.0.0.1:8000/metrics>

### 3. Beispiel-Request für eine Vorhersage senden

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "sepal_length_cm": 5.1,
    "sepal_width_cm": 3.5,
    "petal_length_cm": 1.4,
    "petal_width_cm": 0.2
  }'
```

Jeder Request wird an `monitoring/requests.csv` angehängt. Diese Datei nutzt später der Evidently-Report.

Die Messwerte müssen positive, endliche Zahlen sein. Ungültige Requests geben HTTP 422 zurück, ohne ins Vorhersage-Log zu gelangen.

### 4. Prometheus und Grafana starten

Beende die lokale API mit `Ctrl + C`, bevor du den gesamten Stack startest: Docker nutzt ebenfalls Port 8000. Führ Compose im Stammverzeichnis des Repositorys aus:

```bash
docker compose -f solution/docker-compose.yaml up --build -d
```

Öffne:

- Prometheus: <http://127.0.0.1:9090>
- Grafana: <http://127.0.0.1:3000>

Standard-Zugangsdaten für Grafana:

- Benutzername: `admin`
- Passwort: `admin`

Das Dashboard wird automatisch provisioniert und zeigt die Anzahl der Requests und die durchschnittliche Latenz. Sende den Beispiel-Batch unten, um die API-Metriken und das Request-Log des Containers zu füllen.

### 5. Evidently-Report erzeugen

Sende bei laufender API den mitgelieferten Batch aus sechs Requests, zwei Beobachtungen pro Iris-Klasse:

```bash
uv run python solution/src/send_sample_requests.py
```

Erzeug dann den Report:

```bash
uv run python solution/src/generate_report.py
```

Öffne `solution/monitoring/reports/data_drift_report.html` in einem Browser. Der Report ist ein statischer Snapshot: Führ den Befehl für den Report nach neuen Requests erneut aus. Grafana aktualisiert die API-Metriken separat.

Die **Referenz** ist die vollständige Iris-CSV unter `solution/data/raw/iris.csv`, nicht nur der Trainingsdatensatz. Die **aktuellen** Daten enthalten jeden erfolgreichen Vorhersage-Request in `solution/monitoring/requests.csv`, ohne Filter auf ein Zeitfenster. Beide sind auf die vier Messwerte der Eingabe beschränkt; Labels und Vorhersagen sind ausgeschlossen.

| Element des Reports | Was du prüfst |
|---|---|
| Zusammenfassung des Datensatzes | Anzahl und Anteil driftender Features. Der Standard-Schwellenwert für den Dataset Drift liegt bei 50%, hier also bei zwei der vier Features. |
| Ergebnisse pro Feature | Methode, Score, Schwellenwert und Drift-Status. Die Scores hängen von der Methode ab und sind nicht immer p-Werte; siehe die [Standardauswahl der Methode](https://docs.evidentlyai.com/metrics/preset_data_drift) von Evidently. |
| Verteilungsplots | Klapp ein Feature auf, um Referenz- und aktuelle Werte zu vergleichen und die Verschiebung zu untersuchen. |

Drift ist kein Maß für die Treffsicherheit der Vorhersagen und kein automatischer Grund für ein Retraining. Das Log enthält keine Ground-Truth-Labels, und der Batch aus sechs Requests demonstriert nur den Workflow. Das Minimum von fünf Zeilen im Skript ist kein Schwellenwert für statistische Verlässlichkeit; interpretiere die Ergebnisse auf Basis eines größeren, repräsentativen Batches.

## Smoke-Check der API

Führ nach dem Training dieselbe Prüfung aus wie der GitHub-Actions-Workflow der Musterlösung:

```bash
uv run --directory solution python -m src.check_api
```

Sie prüft `/health`, eine gültige Vorhersage und HTTP 422 für einen negativen Messwert. Es muss kein Server laufen, und die Prüfung nutzt ein temporäres Request-Log, damit sie den Monitoring-Verlauf nicht verändert.

## Aufräumen

Beende den Compose-Stack, wenn du fertig bist:

```bash
docker compose -f solution/docker-compose.yaml down
```

Das lokal erzeugte Modell, das Request-Log und die Reports bleiben dabei für deinen nächsten Durchlauf erhalten.
