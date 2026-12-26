# V1.0 local workbench

Python 3.11+ only for the default local workbench. Extract this source package, then run `python start.py` (Windows: start.bat; macOS/Linux: sh start.sh). The application opens http://127.0.0.1:8765 and stores data in data/workbench.sqlite3. Use `--port 8766` to run alongside another product. For a copy installation: `python start.py --install-dir /path/to/new/folder --install-only`.

The default workbench provides business calculations, JSON sample/import/edit, report display, SQLite analysis history, search/reuse/deletion and complete JSON export. Simulated examples are labeled. This release is decision support only; no validated industry accuracy is claimed. The optional Streamlit/third-party professional adapters from previous revisions remain available using `python start_advanced.py`; they are separate from the default offline distribution's acceptance scope.

## Prior development notes (optional adapters)

# Aqua Leak Intelligence

City water-network leak diagnosis software. V1 focuses on reproducible sensor-residual triage and network-aware candidate ranking. It is an engineering decision-support prototype, not an autonomous valve controller or a substitute for field confirmation.

## Scope
- Ingest timestamped pressure observations and expected baselines.
- Detect statistically transparent pressure residual events.
- Rank candidate pipe segments using endpoint proximity and residual evidence.
- Preserve input provenance and explain each score.
- Later: EPANET/WNTR scenario calibration, GIS import, sensor-placement evaluation.

## Run
Python 3.11+

```bash
python -m pip install -e '.[dev]'
pytest
```

## Data and claims
The bundled tests use synthetic fixtures only. No field performance or localization accuracy is claimed. EPANET/WNTR are optional future integrations; their licenses and notices must be reviewed before distribution. No third-party code is copied into this repository.

## AI research/tooling policy
AI-Scientist and other research agents may propose hypotheses or test plans only. Never accept generated results without executable tests and provenance. Do not send private utility telemetry to external models without authorization.

## Software registration evidence
Keep dated release tags, source snapshots, test logs, screenshots, requirements, and a user manual. Application materials must describe implemented functions only. Verify authorship, employer ownership, third-party license obligations, and current Chinese copyright-registration requirements before filing.
