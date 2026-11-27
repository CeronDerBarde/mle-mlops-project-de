# Projektbeschreibung

Dieses Projekt ist bewusst klein, bildet aber den Workflow eines echten ML-Systems in Produktion ab. Der Schwerpunkt liegt nicht darauf, ein komplexeres Modell zu bauen, sondern darauf zu zeigen, dass der gesamte Weg vom Training über das Deployment bis zum Monitoring reproduzierbar, automatisiert und leicht zu untersuchen ist.

## Hauptaufgabe

Bau einen kleinen, aber vollständigen MLOps-Workflow rund um das Modell, das du in der Einführung in Evidently trainiert hast. Eine Kopie des Trainings-Notebooks ist in [01-train-ml-model.ipynb](01-train-ml-model.ipynb) mitgeliefert, du musst es also nicht aus einem anderen Repository holen.

Das mitgelieferte Modell nutzt abgeschlossene Taxifahrten für ein historisches Replay. `trip_distance` ist die vom Taxameter während der Fahrt gemessene Strecke, keine Schätzung, die bei der Abholung verfügbar ist. Mach diesen Rahmen deutlich, wenn du deine API und deine Monitoring-Ergebnisse präsentierst.

Wenn du eine lauffähige Baseline möchtest, mit der du deine eigene Arbeit vergleichen kannst, sieh dir die Referenzimplementierung in [solution/README.md](solution/README.md) an. Sie zeigt mit Iris dieselben betrieblichen Schritte an einem kleinen lokalen Datensatz; dein Projekt soll das mitgelieferte Taxi-Modell refaktorisieren.

Dein fertiges Projekt soll zeigen, dass du vom Experimentieren zum Betrieb übergehen kannst:

- Der Trainingscode ist außerhalb eines Notebooks wiederverwendbar.
- Die Trainingsdaten sind mit DVC versioniert.
- Modell-Runs und Artefakte werden mit MLflow nachverfolgt.
- Das Retraining ist mit GitHub Actions automatisiert.
- Das trainierte Modell wird über eine API geservt.
- Die API und das Modellverhalten werden mit Evidently, Prometheus und Grafana überwacht.

## Empfohlener Workflow

### 1. Trainingscode refaktorisieren

**Ziel:** Verschieb die Trainingslogik aus dem ursprünglichen Notebook in Python-Dateien, die sich wiederholt ausführen lassen.

Empfohlene Schritte:

- Starte mit [01-train-ml-model.ipynb](01-train-ml-model.ipynb) und prüf seine Baseline, bevor du refaktorisierst.
- Erstell einen kleinen Einstiegspunkt für das Training wie `src/train.py`.
- Verschieb Vorverarbeitung, Training und Evaluation in wiederverwendbare Funktionen.
- Speichere das trainierte Artefakt an einem vorhersehbaren Ort.

Abgabe:

- Trainingscode außerhalb des Notebooks.
- Ein wiederholbarer Befehl für das Training.
- Ein gespeichertes Modellartefakt.

### 2. Daten versionieren und Experimente nachverfolgen

**Ziel:** Mach die Eingaben und Ausgaben des Trainings reproduzierbar.

Empfohlene Schritte:

- Versioniere den Trainingsdatensatz mit DVC.
- Konfiguriere ein MLflow-Experiment.
- Protokolliere Parameter, Metriken und Modellartefakte für jeden Trainings-Run.

Abgabe:

- Per Commit im Repository gespeicherte DVC-Metadaten.
- Ein MLflow-Run, der mindestens eine erfolgreiche Ausführung des Trainings zeigt.

Tipps:

- Initialisiere DVC für deine Taxi-Pipeline im Stammverzeichnis des Repositorys. `solution/.dvc/` gehört zum separaten Iris-Beispiel.
- Halte das erste DVC-Setup einfach.
- Versioniere nur die Daten, die du brauchst, um das Training zu reproduzieren.

### 3. Training mit GitHub Actions automatisieren

**Ziel:** Führ die Trainingspipeline automatisch in der CI aus.

Der mitgelieferte [Workflow der Musterlösung](.github/workflows/reference-solution.yaml) validiert nur die Iris-Lösung. Erstell einen Workflow für deine Taxi-Pipeline oder pass einen an; ein erfolgreicher Run der Musterlösung validiert nicht deinen eigenen Trainingscode.

Empfohlene Schritte:

- Erstell einen Workflow, der die Abhängigkeiten installiert und das Trainingsskript ausführt.
- Verwende Python 3.13, `uv sync --locked` und `uv run`, damit die CI dieselben fixierten Abhängigkeiten nutzt wie deine lokale Umgebung.
- Stell sicher, dass der Workflow auf die Daten zugreifen kann, die das Training braucht.
- Protokolliere den Trainings-Run als Teil des Workflows in MLflow.

Abgabe:

- Ein funktionierender GitHub-Actions-Workflow.
- Ein Nachweis, dass der Workflow erfolgreich durchläuft.

### 4. Modell über eine API serven

**Ziel:** Stell das zuletzt trainierte Modell über einen Inferenz-Endpoint zur Verfügung.

Empfohlene Schritte:

- Verwende die API, die du vorher gebaut hast, wieder oder pass sie an.
- Lade das trainierte Artefakt beim Start.
- Füg einen Vorhersage-Endpoint mit einem klaren Schema für Request und Response hinzu.

Abgabe:

- Lauffähiger API-Code.
- Ein Beispiel-Request, der eine Vorhersage zurückgibt.

### 5. Monitoring hinzufügen

**Ziel:** Verfolg sowohl das Systemverhalten als auch das Modellverhalten nach.

Empfohlene Schritte:

- Stell API-Metriken für Prometheus zur Verfügung.
- Erstell mindestens ein Grafana-Dashboard.
- Sende einen Batch von Requests an die API, um die Metriken und die Monitoring-Daten zu füllen.
- Konfiguriere Evidently, um Vorhersagen, Eingabedaten oder Drift-Indikatoren zu überwachen.

Abgabe:

- Sichtbare Prometheus-Metriken.
- Ein Grafana-Dashboard mit mindestens einem nützlichen Panel.
- Ausgaben oder Reports von Evidently, die mit deinem Vorhersageablauf verbunden sind.

## Empfohlene Architektur

Du musst diese Struktur nicht genau übernehmen, aber ein Projekt wie das folgende ist meist leicht zu prüfen:

```text
.
├── .github/workflows/
├── data/
├── src/
│   ├── train.py
│   ├── preprocess.py
│   └── api.py
├── monitoring/
├── models/
├── dvc.yaml
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

## Bonusideen

- Vergleich einen Baseline-Batch von Requests mit einem absichtlich verschobenen Batch und interpretiere den Drift-Report.
- Lös ein Retraining aus, wenn du relevanten Data Drift erkennst.
- Füg einen kleinen Smoke-Test für die API oder den Einstiegspunkt für das Training hinzu.
