import pandas as pd
from compliance_scan import scan_config

def generate_report():
    findings = scan_config()
    df = pd.DataFrame(findings, columns=["Control", "Finding", "Expected"])
    df.to_csv("data/compliance_report.csv", index=False)
    print("✅ Compliance report generated at data/compliance_report.csv")

if __name__ == "__main__":
    generate_report()
