#!/usr/bin/env python3
"""Validate the non-removable/supervised flags in an Apple ADE Profile response.

This validates only the ADE response flags. It does not prove device assignment,
server reachability, certificate validity, or successful enrollment.
"""
import json
import sys
from pathlib import Path


def validate(data):
    if not isinstance(data, dict):
        return ["top-level JSON value must be an object"]
    profile = data.get("profile", data)
    if not isinstance(profile, dict):
        return ["profile must be an object"]
    errors = []
    if profile.get("is_supervised") is not True:
        errors.append("is_supervised must be true")
    if profile.get("is_mdm_removable") is not False:
        errors.append("is_mdm_removable must be false")
    return errors


def main():
    if len(sys.argv) != 2:
        print(f"Usage: {Path(sys.argv[0]).name} ADE_PROFILE_RESPONSE.json", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read valid JSON: {exc}", file=sys.stderr)
        return 2
    errors = validate(data)
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print("PASS: ADE response declares supervised=true and MDM removable=false.")
    print("This does not verify ABM/ASM assignment, the MDM service, or device enrollment.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
