import json

RULES = {
    "password_length": 12,
    "multi_factor_auth": True,
    "encryption": "AES-256"
}

def scan_config(config_file="data/sample_config.json"):
    with open(config_file) as f:
        config = json.load(f)

    findings = []
    for rule, req in RULES.items():
        if rule not in config:
            findings.append((rule, "missing", req))
        elif config[rule] != req:
            findings.append((rule, f"{config[rule]} != {req}", req))
    return findings
