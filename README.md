<p align="center"><img src="assets/cyber-legends-official-logo.png" alt="Cyber Legends official logo" width="260"></p>

# Data Classification Tagger

Check data classification coverage, labelling and handling controls.

Part of the Cyber Legends GitHub expansion (compliance). Offline, Python 3.10+,
standard library only. No network calls, no telemetry, no data leaves your machine.

![Workflow](assets/workflow.svg)

## Quick start

```bash
python3 src/data_classification_tagger.py --input examples/sample.json
python3 src/data_classification_tagger.py --input examples/failing.json --fail-under 90
python3 -m unittest discover -s tests -v
```

## Checks

| Field | Expected | Severity | Finding |
|---|---|---|---|
| `classified_pct` | >= `95` | high | Classification coverage low |
| `labels_applied` | == `True` | medium | Labels not applied |
| `confidential_encrypted` | == `True` | critical | Confidential data not encrypted |
| `dlp_enabled` | == `True` | high | DLP not enabled |
| `owner_coverage_pct` | >= `90` | medium | Data owner coverage low |

## Output

JSON with `score` (0-100), `grade` (`pass` >= 90, `review` >= 70, else `fail`),
`checks`, `passed`, and `findings` (field, severity, message, expected, actual).
Missing fields fail their check rather than being silently skipped.

## Examples

- `examples/sample.json` - passing evidence
- `examples/failing.json` - one control missing, for CI gate testing

## Limitations

This tool checks the evidence values you supply; it does not collect evidence
from live systems and is not legal, audit or compliance advice. Verify findings
against your own policies and qualified reviewers before acting.

## License and security

MIT - see [LICENSE](LICENSE). Vulnerability reporting: [SECURITY.md](SECURITY.md).

Cyber Legends, Lahore - https://cyberlegends.org - info@cyberlegends.org
Imagin The Possibility
