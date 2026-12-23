# Sample underwriting input

`underwriting_input.csv` uses synthetic demonstration values already used by
the backend integration test. It contains no customer or company records and
should not be treated as anonymized real-world data. Its first column contains
metric labels and the year columns contain numeric values, matching the CSV
table format understood by the upload extractor.

The `/upload` flow requires approved documents from all five mandatory
categories; this single CSV demonstrates the expected file shape but does not
bypass that requirement. To generate a sample CAM-style PDF without uploading
documents, start the backend and run the report helper from the repository
root:

```powershell
cd backend
python -m uvicorn app.main:app --reload
```

In another terminal:

```powershell
python samples/generate_sample_report.py
```

The helper reads the CSV, requests a risk score from `/risk-score`, generates a
PDF through `/generate-final-report`, then saves it as
`samples/generated_cam_report.pdf`. Set `INTELLI_CREDIT_API_URL` to use another
backend URL. If `API_AUTH_TOKEN` is configured on the backend, set the same
environment variable before running the helper.
