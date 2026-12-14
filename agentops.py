"""Offline evidence check for a single candidate. No external actions."""
import json
import re
import sys


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate field")
    return result


def record(value, fields):
    if type(value) is not dict or set(value) != set(fields.split()):
        raise ValueError("unexpected shape")
    for item in value.values():
        if type(item) is not str or not re.fullmatch("[a-z0-9_-]{1,64}", item):
            raise ValueError("invalid token")


def evaluate(data):
    if type(data) is not dict or set(data) != {"candidate", "review", "ci"}:
        raise ValueError("invalid envelope")
    candidate, review, ci = data["candidate"], data["review"], data["ci"]
    record(candidate, "sha author status")
    record(review, "sha reviewer verdict")
    record(ci, "sha result")
    for item in (candidate, review, ci):
        if not re.fullmatch("[0-9a-f]{40}", item["sha"]):
            raise ValueError("invalid commit")
    checks = {
        "wrong_stage": candidate["status"] == "testing",
        "self_review": candidate["author"] != review["reviewer"],
        "stale_review": candidate["sha"] == review["sha"],
        "unapproved": review["verdict"] == "approved",
        "stale_ci": candidate["sha"] == ci["sha"],
        "ci_unsuccessful": ci["result"] == "success",
    }
    return [reason for reason, passed in checks.items() if not passed]


def main():
    try:
        evidence = json.load(sys.stdin, object_pairs_hook=unique_object)
        reasons = evaluate(evidence)
    except (ValueError, OSError, RecursionError):
        print('{"decision":"invalid","reasons":["invalid_input"]}')
        return 2
    decision = "hold" if reasons else "ready_for_human_review"
    print(json.dumps({"decision": decision, "reasons": reasons}))
    return int(bool(reasons))


if __name__ == "__main__":
    sys.exit(main())
