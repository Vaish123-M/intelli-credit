from __future__ import annotations

import csv
import json
import os
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import Request, urlopen


SAMPLE_CSV = Path(__file__).with_name("underwriting_input.csv")
DEFAULT_API_URL = "http://127.0.0.1:8000"
COMPANY_NAME = "Synthetic Demo Company"


def _read_financial_metrics() -> dict[str, float]:
    with SAMPLE_CSV.open(newline="", encoding="utf-8") as sample_file:
        rows = {
            row["metric"].strip().lower(): row
            for row in csv.DictReader(sample_file)
        }

    return {
        "revenue": float(rows["revenue"]["2024"]),
        "ebitda": float(rows["ebitda"]["2024"]),
        "debt": float(rows["borrowings"]["2024"]),
        "equity": float(rows["equity"]["2024"]),
    }


def _post_json(api_url: str, path: str, payload: dict[str, object]) -> dict[str, object]:
    headers = {"Content-Type": "application/json"}
    api_token = os.getenv("API_AUTH_TOKEN", "").strip()
    if api_token:
        headers["Authorization"] = f"Bearer {api_token}"

    request = Request(
        urljoin(f"{api_url.rstrip('/')}/", path.lstrip("/")),
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def main() -> None:
    api_url = os.getenv("INTELLI_CREDIT_API_URL", DEFAULT_API_URL)
    financial_analysis = _read_financial_metrics()
    external_intelligence: dict[str, object] = {}
    risk_decision = _post_json(
        api_url,
        "/risk-score",
        {
            "company_name": COMPANY_NAME,
            "financial_analysis": financial_analysis,
            "external_intelligence": external_intelligence,
        },
    )
    report = _post_json(
        api_url,
        "/generate-final-report",
        {
            "company_name": COMPANY_NAME,
            "financial_analysis": financial_analysis,
            "external_intelligence": external_intelligence,
            "risk_decision": risk_decision,
        },
    )

    report_url = str(report["final_report_url"])
    download_url = urljoin(f"{api_url.rstrip('/')}/", report_url.lstrip("/"))
    output_path = Path(__file__).with_name("generated_cam_report.pdf")
    with urlopen(download_url, timeout=30) as response:
        output_path.write_bytes(response.read())

    print(f"Generated sample report: {output_path}")


if __name__ == "__main__":
    main()
