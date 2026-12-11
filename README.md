# Meridian Web Services — Streamlit E-Portfolio

A Streamlit portfolio built from the supplied:
- `Meridian_HCM_Presentation_v2.pptx`
- `Meridian_AWS_Cloud_Subscription_Model_Tesco_Benchmark_Aligned.xlsx`

## Features
- Business model and Business Model Canvas
- Interactive revenue calculator and revenue chart
- Manpower cost build-up and workforce chart
- Illustrative operating cost / P&L calculations and chart
- HCM framework, Cloud Engineer KSAB, sourcing, capability development, engagement and retention
- Mentor feedback form with CSV export
- Source notes and planning assumptions

## Run locally
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Deploy with GitHub + Streamlit Community Cloud
1. Create a new GitHub repository.
2. Upload `app.py`, `requirements.txt`, and `README.md`.
3. Open Streamlit Community Cloud and connect the repository.
4. Select `app.py` as the app entry point and deploy.

## Important modelling notes
All business and financial values are planning assumptions from the supplied workbook/presentation, not actual operating results. The base case uses ₹100 Cr annual revenue, 153 planned positions, average fixed salary assumptions, 18% benefits/statutory allowance, 5% hiring/onboarding/training reserve, ₹3 Cr depreciation, ₹1 Cr interest and a 25% tax provision. AWS customer consumption is excluded unless it is re-billed. Confirm the commercial route, AWS partner permissions and billing treatment before treating the model as approved.

The mentor section is a form for recording actual feedback; it does not invent meeting details. The public profile mentioned in the presentation is labelled as an unverified potential sourcing lead, not a confirmed candidate.


## Deployment troubleshooting
The app uses Streamlit's built-in charts and does not require Plotly.
Keep `app.py` and `requirements.txt` together in the repository root (or configure the
correct app directory in Streamlit Community Cloud). After committing both files,
open Streamlit Community Cloud → Manage app → Reboot. If dependency installation
is still using an old environment, use the app's Reboot / Clear cache option.
