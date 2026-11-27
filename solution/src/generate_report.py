"""Erzeugt einen statischen Drift-Report zu den Eingaben aus dem Request-Verlauf der API."""

from pathlib import Path

import pandas as pd
from evidently import Report
from evidently.presets import DataDriftPreset

ROOT_DIR = Path(__file__).resolve().parents[1]
REFERENCE_DATA_PATH = ROOT_DIR / "data" / "raw" / "iris.csv"
REQUEST_LOG_PATH = ROOT_DIR / "monitoring" / "requests.csv"
REPORT_PATH = ROOT_DIR / "monitoring" / "reports" / "data_drift_report.html"

FEATURE_COLUMNS = [
    "sepal_length_cm",
    "sepal_width_cm",
    "petal_length_cm",
    "petal_width_cm",
]


def generate_report() -> Path:
    """Vergleicht die vollständige Iris-Referenz mit allen protokollierten Eingaben der Requests."""
    if not REQUEST_LOG_PATH.exists():
        raise FileNotFoundError(
            "The request log is missing. Send a few requests to the API before "
            "running the Evidently report."
        )

    # Alle gespeicherten Zeilen nutzen und nur die Eingaben behalten: Labels und Vorhersagen ausschließen.
    reference_data = pd.read_csv(REFERENCE_DATA_PATH)[FEATURE_COLUMNS]
    current_data = pd.read_csv(REQUEST_LOG_PATH)[FEATURE_COLUMNS]

    # Diese Absicherung für die Demo ist kein Schwellenwert für statistische Verlässlichkeit.
    if len(current_data) < 5:
        raise ValueError(
            "The request log needs at least five rows for this demonstration. "
            "Send more prediction requests first."
        )

    # Das Preset definiert die Drift-Prüfungen; run berechnet sie für diese beiden Datensätze.
    report = Report(metrics=[DataDriftPreset()])
    snapshot = report.run(reference_data=reference_data, current_data=current_data)

    # Einen statischen Snapshot exportieren; nach neuen Requests muss dieses Skript erneut laufen.
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    snapshot.save_html(str(REPORT_PATH))
    return REPORT_PATH


if __name__ == "__main__":
    output_path = generate_report()
    print(f"Wrote Evidently report to {output_path}")
