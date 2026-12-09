import streamlit as st
from calculator import (
    gst_calculate, emi_calculate, sip_future_value, compound_interest,
    profit_loss, tds_calculate, currency_convert, loan_eligibility,
    export_costing, income_tax_estimate
)

st.set_page_config(page_title="AI Calculator Pro", page_icon="🧮", layout="wide")
st.title("🧮 AI Calculator Pro")
st.caption("Phase 1 • 10 practical calculators • Free starter project")
st.info("Important Notice\n\n"
    "AI Calculator Pro provides calculation tools for general "
    "information and educational purposes only. Results are estimates "
    "and should not be considered professional tax, financial, "
    "investment, lending or legal advice. Please verify all calculations, "
    "applicable rates and current government regulations before making "
    "business or financial decisions.")

# Google Analytics tracking
import streamlit.components.v1 as components

GA_MEASUREMENT_ID = "G-GYD03WVEZJ"

components.html(
    f"""
    <script async src="https://www.googletagmanager.com/gtag/js?id={GA_MEASUREMENT_ID}"></script>
    <script>
        window.dataLayer = window.dataLayer || [];
        function gtag(){{dataLayer.push(arguments);}}
        gtag('js', new Date());
        gtag('config', '{GA_MEASUREMENT_ID}');
    </script>
    """,
    height=0,
)


currency = "₹"
def money(label, value):
    st.metric(label, f"{currency}{value:,.2f}")

with st.sidebar:
    st.header("Calculator menu")
    choice = st.radio("Choose a calculator", [
        "GST Calculator", "Income Tax Estimator", "EMI Calculator",
        "SIP Calculator", "Compound Interest", "Profit & Loss",
        "TDS Calculator", "Currency Converter", "Loan Eligibility",
        "Export Costing"
    ])
    st.divider()
    st.caption("AI assistant, accounts and live exchange rates are planned for later phases.")

st.subheader(choice)

if choice == "GST Calculator":
    a, b = st.columns(2)
    amount = a.number_input("Amount (₹)", min_value=0.0, value=50000.0, step=100.0)
    rate = b.number_input("GST rate (%)", min_value=0.0, value=18.0, step=0.5)
    mode = st.radio("Amount type", ["Exclusive of GST", "Inclusive of GST"], horizontal=True)
    if st.button("Calculate GST", type="primary"):
        r = gst_calculate(amount, rate, "exclusive" if mode.startswith("Exclusive") else "inclusive")
        x, y, z = st.columns(3)
        x.metric("Taxable amount", f"₹{r['base_amount']:,.2f}")
        y.metric("GST amount", f"₹{r['gst']:,.2f}")
        z.metric("Total amount", f"₹{r['total']:,.2f}")

elif choice == "Income Tax Estimator":
    st.warning("Enter the slab settings applicable to the financial year and tax regime you want to estimate. Defaults are examples, not official current tax slabs.")
    income = st.number_input("Taxable income (₹)", min_value=0.0, value=1000000.0, step=10000.0)
    c1, c2, c3 = st.columns(3)
    exemption = c1.number_input("Basic exemption (₹)", min_value=0.0, value=400000.0, step=50000.0)
    l1 = c2.number_input("Slab 1 upper limit (₹)", min_value=0.0, value=800000.0, step=50000.0)
    r1 = c3.number_input("Slab 1 rate (%)", min_value=0.0, value=5.0, step=1.0)
    c4, c5 = st.columns(2)
    l2 = c4.number_input("Slab 2 upper limit (₹)", min_value=0.0, value=1200000.0, step=50000.0)
    r2 = c5.number_input("Slab 2 rate (%)", min_value=0.0, value=10.0, step=1.0)
    top = st.number_input("Rate above slab 2 (%)", min_value=0.0, value=20.0, step=1.0)
    if st.button("Estimate income tax", type="primary"):
        try:
            r = income_tax_estimate(income, exemption, l1, r1, l2, r2, top)
            money("Estimated tax before cess etc.", r["estimated_tax"])
            money("Income after estimated tax", r["income_after_estimated_tax"])
            st.caption(r["note"])
        except ValueError as e: st.error(str(e))

elif choice == "EMI Calculator":
    c1, c2, c3 = st.columns(3)
    p = c1.number_input("Loan amount (₹)", min_value=1.0, value=1000000.0, step=50000.0)
    rate = c2.number_input("Annual interest (%)", min_value=0.0, value=9.0, step=0.25)
    months = c3.number_input("Tenure (months)", min_value=1, value=120, step=1)
    if st.button("Calculate EMI", type="primary"):
        r = emi_calculate(p, rate, months)
        x, y, z = st.columns(3)
        x.metric("Monthly EMI", f"₹{r['emi']:,.2f}")
        y.metric("Total interest", f"₹{r['total_interest']:,.2f}")
        z.metric("Total payment", f"₹{r['total_payment']:,.2f}")

elif choice == "SIP Calculator":
    c1, c2, c3 = st.columns(3)
    p = c1.number_input("Monthly investment (₹)", min_value=0.0, value=5000.0, step=500.0)
    rate = c2.number_input("Expected annual return (%)", min_value=0.0, value=12.0, step=0.5)
    months = c3.number_input("Investment period (months)", min_value=1, value=120, step=12)
    if st.button("Calculate SIP", type="primary"):
        r = sip_future_value(p, rate, months)
        x, y, z = st.columns(3)
        x.metric("Invested amount", f"₹{r['invested']:,.2f}")
        y.metric("Estimated gain", f"₹{r['estimated_gain']:,.2f}")
        z.metric("Estimated value", f"₹{r['estimated_value']:,.2f}")
        st.caption("Illustrative projection, not a guaranteed return. Assumes contributions at month-end.")

elif choice == "Compound Interest":
    c1, c2, c3, c4 = st.columns(4)
    p = c1.number_input("Principal (₹)", min_value=0.0, value=100000.0, step=5000.0)
    rate = c2.number_input("Annual interest (%)", min_value=0.0, value=8.0, step=0.5)
    years = c3.number_input("Years", min_value=0.0, value=5.0, step=1.0)
    freq = c4.selectbox("Compounding frequency", [1, 2, 4, 12, 365], format_func=lambda x: {1:"Yearly",2:"Half-yearly",4:"Quarterly",12:"Monthly",365:"Daily"}[x])
    if st.button("Calculate compound interest", type="primary"):
        r = compound_interest(p, rate, years, freq)
        money("Final amount", r["final_value"])
        money("Interest earned", r["interest"])

elif choice == "Profit & Loss":
    c1, c2 = st.columns(2)
    cost = c1.number_input("Cost price (₹)", min_value=0.0, value=800.0, step=50.0)
    selling = c2.number_input("Selling price (₹)", min_value=0.0, value=1000.0, step=50.0)
    if st.button("Calculate profit / loss", type="primary"):
        r = profit_loss(selling, cost)
        money("Profit (+) / Loss (-)", r["profit_or_loss"])
        st.write(f"**Profit margin:** {r['margin_percent']:.2f}%")
        st.write(f"**Markup on cost:** {r['markup_percent']:.2f}%")

elif choice == "TDS Calculator":
    c1, c2 = st.columns(2)
    amount = c1.number_input("Payment amount (₹)", min_value=0.0, value=100000.0, step=5000.0)
    rate = c2.number_input("TDS rate (%)", min_value=0.0, value=2.0, step=0.25)
    if st.button("Calculate TDS", type="primary"):
        r = tds_calculate(amount, rate)
        x, y = st.columns(2)
        x.metric("TDS amount", f"₹{r['tds']:,.2f}")
        y.metric("Net payable", f"₹{r['net_payable']:,.2f}")
        st.caption("Select the legally applicable section, rate, threshold and PAN status separately before using this estimate.")

elif choice == "Currency Converter":
    c1, c2 = st.columns(2)
    amount = c1.number_input("Amount in source currency", min_value=0.0, value=100.0, step=10.0)
    rate = c2.number_input("Exchange rate (target units per 1 source unit)", min_value=0.000001, value=83.0, format="%.6f")
    source = st.text_input("Source currency code", "USD").upper()
    target = st.text_input("Target currency code", "INR").upper()
    if st.button("Convert currency", type="primary"):
        result = currency_convert(amount, rate)
        st.metric(f"{target} amount", f"{result:,.2f}")
        st.caption(f"Manual rate used: 1 {source} = {rate:g} {target}. This is not a live market quote.")

elif choice == "Loan Eligibility":
    c1, c2, c3 = st.columns(3)
    income = c1.number_input("Monthly income (₹)", min_value=0.0, value=80000.0, step=5000.0)
    existing = c2.number_input("Existing monthly EMI (₹)", min_value=0.0, value=10000.0, step=1000.0)
    share = c3.slider("Maximum EMI share of income (%)", 10, 80, 40)
    c4, c5 = st.columns(2)
    rate = c4.number_input("Annual interest (%)", min_value=0.0, value=9.0, step=0.25)
    months = c5.number_input("Loan tenure (months)", min_value=1, value=240, step=12)
    if st.button("Estimate loan eligibility", type="primary"):
        r = loan_eligibility(income, existing, rate, months, share)
        x, y = st.columns(2)
        x.metric("Available EMI capacity", f"₹{r['available_emi']:,.2f}")
        y.metric("Estimated loan amount", f"₹{r['estimated_loan']:,.2f}")
        st.caption("Lender eligibility depends on credit history, obligations, income proof, policy and other factors.")

elif choice == "Export Costing":
    st.write("Enter all cost components in INR. Enter the exchange rate as target foreign-currency units per ₹1.")
    labels = ["Product cost", "Packing", "Inland transport", "Documentation", "Freight", "Insurance", "Other costs"]
    cols = st.columns(3)
    vals = []
    defaults = [100000, 5000, 3000, 2000, 15000, 1000, 2000]
    for i, label in enumerate(labels):
        vals.append(cols[i % 3].number_input(f"{label} (₹)", min_value=0.0, value=float(defaults[i]), step=500.0, key=f"exp_{i}"))
    c1, c2 = st.columns(2)
    qty = c1.number_input("Quantity (units)", min_value=1, value=100, step=1)
    fx = c2.number_input("Foreign currency units per ₹1", min_value=0.000001, value=0.0119, format="%.6f")
    if st.button("Calculate export cost", type="primary"):
        r = export_costing(*vals, qty, fx)
        x, y, z = st.columns(3)
        x.metric("Total cost (INR)", f"₹{r['total_cost_inr']:,.2f}")
        y.metric("Cost per unit (INR)", f"₹{r['cost_per_unit_inr']:,.2f}")
        z.metric("Cost per unit (foreign currency)", f"{r['cost_per_unit_foreign_currency']:,.4f}")

st.divider()
st.caption("AI Calculator Pro • Phase 1 prototype. No user data is stored or sent to an AI service.")
