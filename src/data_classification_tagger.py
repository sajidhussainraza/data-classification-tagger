"""Data Classification Tagger by Cyber Legends. Offline, standard-library only."""
import argparse, json, sys
RULES = [['classified_pct', '>=', 95, 'high', 'Classification coverage low'], ['labels_applied', '==', True, 'medium', 'Labels not applied'], ['confidential_encrypted', '==', True, 'critical', 'Confidential data not encrypted'], ['dlp_enabled', '==', True, 'high', 'DLP not enabled'], ['owner_coverage_pct', '>=', 90, 'medium', 'Data owner coverage low']]
WEIGHTS = {"critical": 25, "high": 15, "medium": 8, "low": 3}

def _passes(actual, op, expected):
    if actual is None:
        return False
    try:
        if op == ">=": return actual >= expected
        if op == "<=": return actual <= expected
        if op == "==": return actual == expected
        if op == "in": return actual in expected
    except TypeError:
        return False
    raise ValueError(f"unknown operator {op}")

def evaluate(data):
    """Return score (0-100), grade and findings for a dict of evidence fields."""
    if not isinstance(data, dict):
        raise TypeError("input must be a JSON object")
    findings = []
    for field, op, expected, severity, message in RULES:
        actual = data.get(field)
        if not _passes(actual, op, expected):
            findings.append({"field": field, "severity": severity, "message": message,
                             "expected": f"{op} {expected!r}", "actual": actual})
    score = max(0, 100 - sum(WEIGHTS[f["severity"]] for f in findings))
    grade = "pass" if score >= 90 else "review" if score >= 70 else "fail"
    return {"tool": "data-classification-tagger", "score": score, "grade": grade,
            "checks": len(RULES), "passed": len(RULES) - len(findings), "findings": findings}

def main(argv=None):
    p = argparse.ArgumentParser(description="Check data classification coverage, labelling and handling controls.")
    p.add_argument("--input", required=True, help="JSON evidence file")
    p.add_argument("--output", help="Write JSON report here instead of stdout")
    p.add_argument("--fail-under", type=int, default=0, help="Exit 1 if score below this")
    a = p.parse_args(argv)
    with open(a.input, encoding="utf-8") as fh:
        result = evaluate(json.load(fh))
    text = json.dumps(result, indent=2)
    if a.output:
        open(a.output, "w", encoding="utf-8").write(text + "\n")
    else:
        print(text)
    return 1 if result["score"] < a.fail_under else 0

if __name__ == "__main__":
    sys.exit(main())
