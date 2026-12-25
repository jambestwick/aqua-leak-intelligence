"""JSON command-line interface for Aqua Leak Intelligence."""
import argparse, json, sys
from .diagnosis import detect_pressure_events, rank_leak_candidates

def main(argv=None):
    parser=argparse.ArgumentParser(description="Explainable water pressure anomaly triage")
    parser.add_argument("input", help="JSON file containing readings, baselines and pipes")
    args=parser.parse_args(argv)
    try:
        with open(args.input, encoding="utf-8") as f: payload=json.load(f)
        events=detect_pressure_events(payload["readings"], payload["baselines"], payload.get("threshold_kpa",15.0))
        candidates=rank_leak_candidates(events, payload.get("pipes",[]))
        print(json.dumps({"events":events,"candidates":candidates,"interpretation":"triage_only_requires_field_confirmation"},ensure_ascii=False,indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"input error: {exc}",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
