"""Validated pure calculation functions for AI Calculator Pro Phase 1."""
import math

def _positive(name, value, allow_zero=True):
    try:
        value = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError(f"{name} must be a finite number.") from None
    if not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number.")
    if value < 0 or (not allow_zero and value == 0):
        raise ValueError(f"{name} must be {'zero or greater' if allow_zero else 'greater than zero'}.")
    return value

def _positive_int(name, value):
    number = _positive(name, value, allow_zero=False)
    if not number.is_integer():
        raise ValueError(f"{name} must be a whole number.")
    return int(number)

def _rate_at_most_100(name, value):
    value = _positive(name, value)
    if value > 100:
        raise ValueError(f"{name} cannot exceed 100%.")
    return value

def gst_calculate(amount, rate_percent, mode="exclusive"):
    amount = _positive("Amount", amount)
    rate = _positive("GST rate", rate_percent)
    if mode == "exclusive":
        tax = amount * rate / 100
        return {"base_amount": amount, "gst": tax, "total": amount + tax}
    if mode == "inclusive":
        base = amount / (1 + rate / 100)
        tax = amount - base
        return {"base_amount": base, "gst": tax, "total": amount}
    raise ValueError("Mode must be 'exclusive' or 'inclusive'.")

def emi_calculate(principal, annual_rate_percent, months):
    p = _positive("Principal", principal, allow_zero=False)
    annual_rate = _positive("Annual interest rate", annual_rate_percent)
    n = _positive_int("Months", months)
    r = annual_rate / 1200
    if r == 0:
        emi = p / n
    else:
        factor = (1 + r) ** n
        emi = p * r * factor / (factor - 1)
    total = emi * n
    return {"emi": emi, "total_payment": total, "total_interest": total - p}

def sip_future_value(monthly_investment, annual_return_percent, months):
    payment = _positive("Monthly investment", monthly_investment)
    annual = _positive("Annual return", annual_return_percent)
    n = _positive_int("Months", months)
    r = annual / 1200
    fv = payment * n if r == 0 else payment * (((1 + r) ** n - 1) / r)
    invested = payment * n
    return {"invested": invested, "estimated_value": fv, "estimated_gain": fv - invested}

def compound_interest(principal, annual_rate_percent, years, compounds_per_year=1):
    p = _positive("Principal", principal)
    rate = _positive("Annual interest rate", annual_rate_percent)
    t = _positive("Years", years)
    m = _positive_int("Compounds per year", compounds_per_year)
    value = p * (1 + rate / (100 * m)) ** (m * t)
    return {"final_value": value, "interest": value - p}

def profit_loss(selling_price, cost_price):
    selling = _positive("Selling price", selling_price)
    cost = _positive("Cost price", cost_price)
    profit = selling - cost
    return {"profit_or_loss": profit,
            "margin_percent": (profit / selling * 100) if selling else 0.0,
            "markup_percent": (profit / cost * 100) if cost else 0.0}

def tds_calculate(amount, rate_percent):
    base = _positive("Payment amount", amount)
    rate = _rate_at_most_100("TDS rate", rate_percent)
    tds = base * rate / 100
    return {"tds": tds, "net_payable": base - tds}

def currency_convert(amount, exchange_rate):
    value = _positive("Amount", amount)
    rate = _positive("Exchange rate", exchange_rate, allow_zero=False)
    return value * rate

def loan_eligibility(monthly_income, existing_emi, annual_rate_percent, months, max_emi_share_percent=40):
    income = _positive("Monthly income", monthly_income)
    existing = _positive("Existing monthly EMI", existing_emi)
    share = _rate_at_most_100("Maximum EMI share", max_emi_share_percent)
    available_emi = max(0.0, income * share / 100 - existing)
    n = _positive_int("Months", months)
    annual = _positive("Annual interest rate", annual_rate_percent)
    r = annual / 1200
    if r == 0:
        principal = available_emi * n
    else:
        principal = available_emi * (1 - (1 + r) ** (-n)) / r
    return {"available_emi": available_emi, "estimated_loan": principal}

def export_costing(product_cost, packing, inland_transport, documentation, freight, insurance, other_costs, quantity, exchange_rate=1.0):
    fields = [product_cost, packing, inland_transport, documentation, freight, insurance, other_costs]
    total = sum(_positive("Cost component", x) for x in fields)
    qty = _positive("Quantity", quantity, allow_zero=False)
    fx = _positive("Exchange rate", exchange_rate, allow_zero=False)
    return {"total_cost_inr": total, "cost_per_unit_inr": total / qty,
            "total_cost_in_foreign_currency": total * fx,
            "cost_per_unit_foreign_currency": total / qty * fx}

def income_tax_estimate(taxable_income, basic_exemption, slab1_limit, slab1_rate, slab2_limit, slab2_rate, top_rate):
    income = _positive("Taxable income", taxable_income)
    exemption = _positive("Basic exemption", basic_exemption)
    l1 = _positive("Slab 1 upper limit", slab1_limit)
    r1 = _rate_at_most_100("Slab 1 rate", slab1_rate)
    l2 = _positive("Slab 2 upper limit", slab2_limit)
    r2 = _rate_at_most_100("Slab 2 rate", slab2_rate)
    r3 = _rate_at_most_100("Top slab rate", top_rate)
    if l1 < exemption or l2 < l1:
        raise ValueError("Slab limits must be in ascending order and not below the exemption.")
    taxable = max(0.0, income - exemption)
    band1 = min(taxable, l1 - exemption)
    band2 = min(max(0.0, taxable - band1), l2 - l1)
    band3 = max(0.0, taxable - band1 - band2)
    tax = band1 * r1 / 100 + band2 * r2 / 100 + band3 * r3 / 100
    return {"estimated_tax": tax, "income_after_estimated_tax": income - tax,
            "note": "Custom slab estimate only; excludes cess, surcharge, rebates and deductions."}
