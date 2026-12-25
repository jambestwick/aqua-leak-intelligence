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
