# AI Calculator Pro – Phase 1

A beginner-friendly Streamlit starter application with 10 calculators:
1. GST
2. Custom-slab income tax estimator
3. EMI
4. SIP future value
5. Compound interest
6. Profit & loss
7. TDS estimate
8. Manual-rate currency converter
9. Loan eligibility estimate
10. Export costing

## Run locally
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Run tests
```bash
python -m unittest -v
```

## Publish using GitHub + Streamlit Community Cloud
1. Create a GitHub repository and upload `app.py`, `calculator.py`, `requirements.txt`.
2. Open https://share.streamlit.io/ and sign in with GitHub.
3. Choose the repository, branch, and `app.py` as the main file.
4. Deploy. Streamlit will provide a public app URL.

## Important limitations
- Income tax uses user-entered custom slabs and excludes cess, surcharge, rebates and deductions.
- TDS uses a user-entered rate and does not determine the correct section, threshold or rate.
- Currency conversion uses a manually entered rate; it is not live.
- SIP uses a fixed assumed annual return and end-of-month contributions; actual returns vary.
- Loan eligibility is a simplified estimate, not a lender approval.
- Export costing does not automatically include customs duty, GST treatment, bank charges, commissions, port charges or destination-country taxes.
- Verify all formulas, inputs and current rules before commercial use.
