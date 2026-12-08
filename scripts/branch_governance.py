"""Read-only Chad Branch Governance v1 configuration and branch inventory audit."""
import argparse
import json
import re
from pathlib import Path

PREFIX = re.compile(r"[a-z][a-z0-9-]*/")
TOPIC = re.compile(r"[a-z][a-z0-9-]*/[a-z0-9]+(?:-[a-z0-9]+)*")


def validate(policy):
    if not isinstance(policy, dict):
        return ["policy must be an object"]
    errors = []
    if policy.get("version") != "1.0":
        errors.append("unsupported version")
    public = policy.get("publication")
    if public not in ("main", "master") or policy.get("integration") != "development":
        errors.append("invalid publication or integration branch")
    permanent = policy.get("permanent")
    if not isinstance(permanent, list) or len(permanent) != 2 or public not in permanent or "development" not in permanent:
        errors.append("expected two distinct permanent branches")
    if type(policy.get("targetActiveTopics")) is not int or policy["targetActiveTopics"] != 3:
        errors.append("expected topic target of three")
    if type(policy.get("reviewAfterDays")) is not int or policy["reviewAfterDays"] != 7:
        errors.append("expected seven-day inactivity review")
    prefixes = policy.get("allowedPrefixes")
    if not isinstance(prefixes, list) or not prefixes or not all(isinstance(p, str) and PREFIX.fullmatch(p) for p in prefixes):
        errors.append("invalid topic prefixes")
    elif len(prefixes) != len(set(prefixes)):
        errors.append("duplicate topic prefixes")
    exceptions = policy.get("exceptions")
    if not isinstance(exceptions, list) or not all(isinstance(p, str) and p and p.strip() == p and not p.startswith("/") for p in exceptions):
        errors.append("invalid exceptions")
    elif len(exceptions) != len(set(exceptions)):
        errors.append("duplicate exceptions")
    if policy.get("agentMayDeleteRefs") is not False or policy.get("administrativeEnforcement") != "owner-managed":
        errors.append("owner-only administration and cleanup required")
    return errors


def audit(policy, refs):
    """Inventory only: no inference of equivalence, inactivity, protection or deletion eligibility."""
    failures = validate(policy)
    if failures:
        raise ValueError("; ".join(failures))
    if not isinstance(refs, list) or not all(isinstance(r, str) and r for r in refs) or len(refs) != len(set(refs)):
        raise ValueError("inventory must contain unique nonempty branch names")
    present = sorted(set(refs) & set(policy["permanent"]))
    missing = sorted(set(policy["permanent"]) - set(refs))
    exempt, topics, legacy = [], [], []
    for ref in sorted(set(refs) - set(present)):
        if any(ref.startswith(e) if e.endswith("/") else ref == e for e in policy["exceptions"]):
            exempt.append(ref)
        elif TOPIC.fullmatch(ref) and any(ref.startswith(p) for p in policy["allowedPrefixes"]):
            topics.append(ref)
        else:
            legacy.append(ref)
    # Conservatively include legacy refs in the inventory budget; activity is not known.
    count = len(topics) + len(legacy)
    return {"permanent": present, "missingPermanent": missing, "exempt": exempt,
            "topics": topics, "legacy": legacy, "nonExemptTopics": count,
            "aboveTarget": count > policy["targetActiveTopics"],
            "aboveExceptionalTotal": len(present) + count > 7,
            "advisory": True, "cleanupAuthorized": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("policy", type=Path)
    parser.add_argument("--inventory", type=Path, help="JSON array of branch names, collected separately")
    args = parser.parse_args()
    try:
        policy = json.loads(args.policy.read_text(encoding="utf-8"))
        errors = validate(policy)
        if errors:
            raise ValueError("; ".join(errors))
        report = audit(policy, json.loads(args.inventory.read_text(encoding="utf-8"))) if args.inventory else {"valid": True, "advisory": True}
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Invalid input: {exc}\n")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
