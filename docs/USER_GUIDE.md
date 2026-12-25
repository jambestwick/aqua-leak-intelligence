# Aqua Leak Intelligence V0.1 User Guide

## Purpose
This release screens pressure readings against user-supplied baselines and ranks pipe segments connected to sensors with detected pressure drops. It is a triage aid, not a calibrated hydraulic inverse model.

## Input JSON
Create a UTF-8 JSON file with `readings` (sensor ID to observed kPa), `baselines` (sensor ID to baseline kPa), optional `threshold_kpa`, and optional `pipes` (objects with `id`, `start_sensor`, `end_sensor`). Example:

```json
{"readings":{"S1":280,"S2":298},"baselines":{"S1":310,"S2":300},"threshold_kpa":15,"pipes":[{"id":"P-01","start_sensor":"S1","end_sensor":"S2"}]}
```

## Run
Install with `python -m pip install -e '.[dev]'`; run `python -m aqua_leak.cli sample.json`; run tests with `pytest -q`.

## Interpret results
An event means observed pressure is at least the configured threshold below baseline. A pipe triage score is the sum of detected endpoint drops. It is not a probability, leak rate, or location guarantee. Verify with hydraulic modelling, sensor calibration, and field inspection before operational action.
