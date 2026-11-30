# Llm Judge Bias Analysis

Evaluate paired model responses for position bias and agreement with human labels.

## Run on Windows
```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m streamlit run app.py
```

Use real independently annotated response pairs and run a judge twice with reversed order. The corrected column must come from a separate mitigation procedure. Sample labels are synthetic; no 35% reduction or 0.84 claim is made.

## Limitations
Demo data and baseline results are not evidence of production performance. Report only measured results; do not claim human annotation, deployment or training that has not been performed.

## Validation scope
The application logic was executed using a mocked Streamlit interface with real pandas, scikit-learn and SQLite operations. See TEST_RESULTS.json. This is not a browser or full Streamlit runtime test: Streamlit could not be installed in the test environment. All evaluation inputs are small demo fixtures (misinformation uses synthetic text); results are not evidence of real-world model performance or CV metrics. No external LLM calls, RoBERTa training, SHAP/LIME or Power BI Desktop testing were performed.
