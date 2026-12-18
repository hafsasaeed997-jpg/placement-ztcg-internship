# placement-ztcg-internship

Week 1: Threat Modeling & Secret Hygiene.
A security lab repo with secret scanning, a disclosure
policy, and a synthetic SIEM log generator.

## What is inside
- `.gitignore` blocks .env files, private keys and logs
- `.gitleaks.toml` scans for leaked tokens and secrets
- `SECURITY.md` explains how to report a vulnerability
- `synthetic_log_generator.py` creates fake security logs

## How to run the log generator
```bash
python synthetic_log_generator.py
```
To save the logs to a file:

python synthetic_log_generator.py > logs.jsonl

The generator uses a fixed seed (42), so it produces
the same 100 events every time: about 70% normal logins,
20% failed logins from one IP, and 10% blocked IDOR probes.

## How to scan for secrets

gitleaks detect --source . --config .gitleaks.toml

## Branch protection recommendations
- Require a pull request before merging into main
- Require at least one approval
- Require status checks to pass before merging
- Block force pushes and branch deletion
- Require signed commits
