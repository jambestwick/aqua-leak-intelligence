# Aqua Leak Intelligence V0.1 User Guide

## Purpose
This release screens pressure readings against user-supplied baselines and ranks pipe segments connected to sensors with detected pressure drops. It is a triage aid, not a calibrated hydraulic inverse model.

## Pressure triage input
Create a UTF-8 JSON file with `readings` (sensor ID to observed kPa), `baselines` (sensor ID to baseline kPa), optional `threshold_kpa`, and optional `pipes` (objects with `id`, `start_sensor`, `end_sensor`). Run `python -m aqua_leak.cli sample.json`.

## Optional EPANET simulation
Install the extra with `python -m pip install -e '.[hydraulics]'`. Run the bundled model with:

```python
from aqua_leak.hydraulics import simulate_pressures
result = simulate_pressures("tests/fixtures/minimal_network.inp")
print(result["pressures_m"])
```

The adapter executes WNTR's EPANET simulator and returns node pressure series. The bundled one-reservoir/one-junction model is an integration fixture, not a representative municipal network. The output is explicitly marked simulated, not field measurement. A hydraulic model with a deliberately configured leak scenario and calibrated observations is required before evaluating leak localization.

## Tests
Install development and hydraulic dependencies with `python -m pip install -e '.[dev,hydraulics]'`; run `pytest -q`.

## Interpretation
An event means observed pressure is at least the configured threshold below baseline. A pipe triage score is the sum of detected endpoint drops. It is not a probability, leak rate, or location guarantee. Verify with hydraulic modelling, sensor calibration, and field inspection before operational action.
