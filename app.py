
import os
import json
import re

import pandas as pd
import plotly.express as px
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

# ==================================================
# VOLTSENSE AI - PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="VoltSense AI",
    page_icon="⚡",
    layout="wide"
)

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


# ==================================================
# CHARCOAL + ROSE PINK THEME
# ==================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
    --bg: #0b0d14;
    --panel: #141824;
    --panel-2: #1a2030;
    --pink: #ff6fae;
    --pink-2: #ff9bc8;
    --violet: #9b8cff;
    --muted: #aeb6c8;
}
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp {
    background:
      radial-gradient(ellipse at 8% 0%, rgba(255,111,174,.16), transparent 34%),
      radial-gradient(ellipse at 92% 8%, rgba(155,140,255,.13), transparent 30%),
      linear-gradient(135deg, #0b0d14 0%, #101421 55%, #0b0d14 100%);
    color: #f5f6fb;
}
[data-testid="stHeader"] { background: rgba(11,13,20,.72); }
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #151927 0%, #10131d 100%);
    border-right: 1px solid rgba(255,111,174,.24);
}
[data-testid="stSidebar"] > div:first-child { padding-top: 1.2rem; }
h1, h2, h3, h4 {
    font-family: 'Space Grotesk', sans-serif !important;
    letter-spacing: -.4px;
    color: #fff !important;
}
h1 { font-size: clamp(2.2rem, 4vw, 3.3rem) !important; }
h2 { font-size: 1.7rem !important; }
p, label, span, .stMarkdown { color: #e7e9f1; }
small, [data-testid="stCaptionContainer"] { color: var(--muted) !important; }
hr { border-color: rgba(255,255,255,.10); margin: 1.6rem 0; }

.volt-hero {
    position: relative; overflow: hidden;
    padding: 30px 34px; margin: 4px 0 26px;
    border-radius: 24px;
    border: 1px solid rgba(255,155,200,.34);
    background: linear-gradient(112deg, rgba(255,111,174,.18), rgba(155,140,255,.12) 55%, rgba(20,24,36,.88));
    box-shadow: 0 18px 55px rgba(0,0,0,.28), inset 0 1px 0 rgba(255,255,255,.08);
}
.volt-hero:after {
    content: "⚡"; position: absolute; right: 5%; top: -24px;
    font-size: 150px; opacity: .08; transform: rotate(12deg);
}
.volt-eyebrow {
    color: #ff9bc8; text-transform: uppercase; letter-spacing: 3px;
    font-size: 11px; font-weight: 800;
}
.volt-hero h1 { margin: 8px 0 6px; color: white !important; }
.volt-hero p { max-width: 720px; color: #c7cddd; margin-bottom: 14px; }
.volt-chip {
    display: inline-block; padding: 7px 12px; margin: 4px 6px 0 0;
    border-radius: 30px; border: 1px solid rgba(255,155,200,.25);
    background: rgba(255,255,255,.055); color: #ffd4e6; font-size: 11px;
}
.volt-feature-banner {
    padding: 23px 26px; border-radius: 18px; margin: 14px 0 20px;
    border: 1px solid rgba(255,111,174,.25);
    background: linear-gradient(110deg, rgba(255,111,174,.13), rgba(155,140,255,.08), rgba(20,24,36,.55));
    box-shadow: 0 12px 30px rgba(0,0,0,.16);
}
.volt-feature-tag { color: #ff9bc8; letter-spacing: 2px; font-size: 10px; font-weight: 800; }
.volt-feature-banner h2 { margin: 7px 0 5px; }
.volt-feature-note { color: #b9c1d3; font-size: 13px; }

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg, rgba(27,33,49,.92), rgba(18,22,33,.94));
    border: 1px solid rgba(255,255,255,.10) !important;
    border-radius: 18px !important;
    box-shadow: 0 14px 36px rgba(0,0,0,.18);
}
div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #20283a, #171d2b);
    border: 1px solid rgba(255,111,174,.24);
    border-radius: 16px; padding: 18px 18px;
    box-shadow: 0 10px 28px rgba(0,0,0,.18);
    transition: transform .2s ease, border-color .2s ease;
}
div[data-testid="stMetric"]:hover {
    transform: translateY(-3px); border-color: rgba(255,155,200,.65);
}
div[data-testid="stMetricLabel"] { color: #aeb6c8 !important; }
div[data-testid="stMetricValue"] { color: #fff !important; font-family: 'Space Grotesk', sans-serif; }
div[data-testid="stMetricDelta"] { font-weight: 700; }

.stButton > button, .stDownloadButton > button, [data-testid="stFormSubmitButton"] button {
    border: 0 !important; border-radius: 12px !important;
    background: linear-gradient(100deg, #f65d9f, #a58bff) !important;
    color: #fff !important; font-weight: 800 !important;
    padding: .72rem 1.1rem !important;
    box-shadow: 0 8px 22px rgba(246,93,159,.22);
    transition: transform .18s ease, filter .18s ease, box-shadow .18s ease;
}
.stButton > button:hover, .stDownloadButton > button:hover,
[data-testid="stFormSubmitButton"] button:hover {
    transform: translateY(-2px); filter: brightness(1.12);
    box-shadow: 0 12px 28px rgba(246,93,159,.32);
}
.stTextInput input, .stNumberInput input, .stTextArea textarea {
    background: #101522 !important; color: #fff !important;
    border: 1px solid #343d55 !important; border-radius: 10px !important;
}
[data-baseweb="select"] > div {
    background: #101522 !important; border-color: #343d55 !important; border-radius: 10px !important;
}
[data-testid="stFileUploader"] section {
    background: rgba(255,255,255,.025); border: 1px dashed rgba(255,155,200,.45);
    border-radius: 15px; padding: 12px;
}
[data-testid="stFileUploader"] section:hover { border-color: #ff9bc8; background: rgba(255,111,174,.06); }
.stTabs [data-baseweb="tab-list"] { gap: 8px; }
.stTabs [data-baseweb="tab"] {
    background: #171d2b; border: 1px solid #343d55;
    border-radius: 10px 10px 0 0; padding: 10px 16px;
}
.stTabs [aria-selected="true"] { background: #f65d9f !important; color: #10121a !important; }
[data-testid="stDataFrame"] { border: 1px solid rgba(255,155,200,.18); border-radius: 12px; overflow: hidden; }
[data-testid="stExpander"] { border: 1px solid rgba(255,155,200,.2); border-radius: 12px; }
.stAlert { border-radius: 13px; }
@media (max-width: 700px) {
    .volt-hero { padding: 23px 20px; }
    .volt-hero:after { font-size: 90px; right: 1%; }
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# GEMINI CLIENT
# ==================================================

def get_client():
    api_key = os.getenv("GEMINI_API_KEY")

    try:
        if not api_key:
            api_key = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        pass

    if not api_key:
        return None

    return genai.Client(api_key=api_key)


# ==================================================
# JSON RESPONSE PARSER
# ==================================================

def parse_json_response(text):
    text = (text or "").strip()
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, re.S)

        if match:
            return json.loads(match.group(0))

        raise ValueError("Gemini did not return valid JSON.")


# ==================================================
# ELECTRICITY BILL EXTRACTION
# ==================================================

def extract_bill(client, uploaded_file, label):

    prompt = f"""
You are extracting information from an electricity bill named {label}.

Return ONLY valid JSON using these keys:

{{
  "utility_type": "electricity",
  "consumer_name": null,
  "bill_number": null,
  "billing_period": null,
  "issue_date": null,
  "due_date": null,
  "previous_reading": null,
  "current_reading": null,
  "units_consumed": null,
  "bill_amount": null,
  "energy_charge": null,
  "fixed_charge": null,
  "taxes_and_other_charges": null,
  "tariff_rate_or_slab": null,
  "meter_reading_type": null,
  "currency": "INR",
  "notes": []
}}

Rules:
- Numeric values must be numbers, not strings.
- Use null when information is unavailable.
- Never invent values.
- Bill amount means total payable amount.
- Units consumed means billed units.
- Mention unclear values in notes.
"""

    part = types.Part.from_bytes(
        data=uploaded_file.getvalue(),
        mime_type=uploaded_file.type or "application/octet-stream"
    )

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=[prompt, part],
        config=types.GenerateContentConfig(temperature=0.1)
    )

    return parse_json_response(response.text)


# ==================================================
# HELPER FUNCTIONS
# ==================================================

def as_number(value):
    try:
        if value is None or value == "":
            return None
        return float(value)
    except (TypeError, ValueError):
        return None


def money(value):
    if value is None:
        return "Not available"
    return f"₹{value:,.2f}"


# ==================================================
# BILL COMPARISON
# ==================================================

def compare_bills(previous, current):

    p_units = as_number(previous.get("units_consumed"))
    c_units = as_number(current.get("units_consumed"))

    p_amount = as_number(previous.get("bill_amount"))
    c_amount = as_number(current.get("bill_amount"))

    result = {}

    result["unit_difference"] = (
        c_units - p_units
        if p_units is not None and c_units is not None
        else None
    )

    result["amount_difference"] = (
        c_amount - p_amount
        if p_amount is not None and c_amount is not None
        else None
    )

    result["unit_change_pct"] = (
        ((c_units - p_units) / p_units * 100)
        if p_units and c_units is not None
        else None
    )

    result["amount_change_pct"] = (
        ((c_amount - p_amount) / p_amount * 100)
        if p_amount and c_amount is not None
        else None
    )

    if (
        p_units is not None and p_units > 0
        and c_units is not None and c_units > 0
        and p_amount is not None
        and c_amount is not None
    ):

        result["previous_effective_rate"] = p_amount / p_units
        result["current_effective_rate"] = c_amount / c_units

        result["effective_rate_change_pct"] = (
            (
                result["current_effective_rate"]
                - result["previous_effective_rate"]
            )
            / result["previous_effective_rate"] * 100
            if result["previous_effective_rate"]
            else None
        )

    else:
        result["previous_effective_rate"] = None
        result["current_effective_rate"] = None
        result["effective_rate_change_pct"] = None

    return result


# ==================================================
# GEMINI BILL INVESTIGATION
# ==================================================

def investigate(client, previous, current, comparison):

    prompt = f"""
You are VoltSense AI, an electricity bill investigation assistant.

Analyse the previous and current electricity bills.

Previous bill:
{json.dumps(previous, ensure_ascii=False)}

Current bill:
{json.dumps(current, ensure_ascii=False)}

Comparison:
{json.dumps(comparison, ensure_ascii=False)}

Explain:
1. What changed between the bills?
2. Why might the bill have increased?
3. Could consumption have increased?
4. Could billing days, fixed charges, taxes or tariff slabs matter?
5. What should the consumer verify?
6. What are the recommended next steps?

Important:
- Do not invent tariff rules.
- Do not claim fraud without evidence.
- Separate facts from possibilities.
- Mention missing information.
- Do not automatically declare a bill incorrect.

Use simple language.
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=0.2)
    )

    return response.text or "No explanation returned."


# ==================================================
# FEATURE 3 - NEXT BILL ESTIMATOR
# ==================================================

def estimate_next_bill(previous, current):

    previous_units = as_number(
        previous.get("units_consumed")
    )

    current_units = as_number(
        current.get("units_consumed")
    )

    current_amount = as_number(
        current.get("bill_amount")
    )

    if (
        previous_units is None
        or current_units is None
        or current_amount is None
        or previous_units < 0
        or current_units <= 0
        or current_amount < 0
    ):
        return None

    unit_difference = current_units - previous_units

    estimated_units = max(
        0,
        current_units + unit_difference
    )

    effective_rate = current_amount / current_units

    estimated_amount = estimated_units * effective_rate

    return {
        "estimated_units": estimated_units,
        "estimated_amount": estimated_amount,
        "unit_difference": unit_difference,
        "effective_rate": effective_rate
    }


# ==================================================
# FEATURE 4 - AI ELECTRICITY SAVING ADVISOR
# ==================================================

def generate_saving_advice(
    client,
    previous,
    current,
    comparison
):

    prompt = f"""
You are VoltSense AI, an electricity-saving advisor.

Previous bill:
{json.dumps(previous, ensure_ascii=False)}

Current bill:
{json.dumps(current, ensure_ascii=False)}

Comparison:
{json.dumps(comparison, ensure_ascii=False)}

Generate personalised electricity-saving recommendations.

Include:

1. Your Electricity Usage Analysis
2. Recommended Energy-Saving Actions
3. Daily Habits to Follow
4. What to Monitor Next Month

Instructions:
- Give 5 to 7 practical suggestions.
- Use simple language.
- Give low-cost suggestions first.
- Consider the actual consumption change.
- Do not assume which appliances the user owns.
- Do not invent tariff rules.
- Do not promise guaranteed savings.
- Do not invent savings percentages or rupee amounts.
- If the bills do not reveal the cause of increased usage,
  clearly explain that.
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=0.4)
    )

    return response.text or "No saving suggestions returned."


# ==================================================
# VOLTSENSE AI HEADER
# ==================================================

st.markdown("""
<div class="volt-hero">
  <div class="volt-eyebrow">AI POWERED · ELECTRICITY INTELLIGENCE</div>
  <h1>⚡ VoltSense AI</h1>
  <p>Turn confusing electricity bills into clear insights. Compare consumption,
  verify meter readings, investigate unusual changes and make smarter energy decisions.</p>
  <span class="volt-chip">✦ Gemini AI analysis</span>
  <span class="volt-chip">◈ Smart bill comparison</span>
  <span class="volt-chip">⌁ Regional language support</span>
  <span class="volt-chip">▤ Appliance insights</span>
</div>
""", unsafe_allow_html=True)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("## ⚡ VoltSense AI")
    st.caption("YOUR PERSONAL ENERGY INTELLIGENCE")

    st.markdown(
        "<div style='padding:12px;border-radius:12px;background:linear-gradient(110deg,rgba(255,111,174,.16),rgba(155,140,255,.12));border:1px solid rgba(255,155,200,.22);font-size:12px;color:#f7dce9'>"
        "Understand every unit. Investigate every change. Make informed decisions."
        "</div>",
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("Our Features")

    st.write("⚡ Electricity Bill Analysis")
    st.write("📊 Bill Comparison")
    st.write("📷 Meter Reading Verification")
    st.write("🔮 Next Bill Estimator")
    st.write("💡 AI Electricity Saving Advisor")
    st.write("🤖 AI Bill Investigation")
    st.write("📝 Complaint Assistant")
    st.write("🔍 Smart Usage Investigator")
    st.write("🌐 Regional Language Assistant")

    st.divider()

    st.info(
        "Upload your previous and current electricity bills "
        "to begin your analysis."
    )

    st.caption(f"AI Model: {MODEL_NAME}")


# ==================================================
# GEMINI CONNECTION
# ==================================================

client = get_client()

if client is None:

    st.error(
        "Gemini API key not found. Check your .env file."
    )

    st.stop()


# ==================================================
# STEP 1 - UPLOAD BILLS
# ==================================================

st.markdown('<div class="volt-feature-tag">01 / START HERE</div>', unsafe_allow_html=True)
st.header("Upload your electricity bills")

col1, col2 = st.columns(2)

with col1:

    previous_file = st.file_uploader(
        "Upload Previous Month Bill",
        type=["pdf", "png", "jpg", "jpeg"],
        key="previous"
    )

with col2:

    current_file = st.file_uploader(
        "Upload Current Month Bill",
        type=["pdf", "png", "jpg", "jpeg"],
        key="current"
    )

meter_photo = st.file_uploader(
    "Optional: Upload Current Meter Photograph",
    type=["png", "jpg", "jpeg"],
    key="meter"
)

analyze = st.button(
    "🔍 Analyse My Electricity Bills",
    type="primary",
    use_container_width=True,
    disabled=not (previous_file and current_file)
)


# ==================================================
# PROCESS BILLS
# ==================================================

if analyze:

    try:

        with st.spinner("Extracting previous electricity bill..."):

            previous_data = extract_bill(
                client,
                previous_file,
                "previous month's bill"
            )

        with st.spinner("Extracting current electricity bill..."):

            current_data = extract_bill(
                client,
                current_file,
                "current month's bill"
            )

        st.session_state["previous_data"] = previous_data
        st.session_state["current_data"] = current_data

        st.session_state["explanation"] = None
        st.session_state["saving_advice"] = None
        st.session_state["meter_result"] = None

        if meter_photo:

            with st.spinner("Reading your electricity meter..."):

                meter_part = types.Part.from_bytes(
                    data=meter_photo.getvalue(),
                    mime_type=meter_photo.type
                )

                meter_prompt = """
Read the electricity meter display.

Return only JSON:

{
  "meter_reading": null,
  "unit": "kWh",
  "notes": []
}

Do not guess unclear digits.
"""

                meter_response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=[meter_prompt, meter_part],
                    config=types.GenerateContentConfig(temperature=0.1)
                )

                st.session_state["meter_result"] = (
                    parse_json_response(meter_response.text)
                )

        st.success("Your electricity bills were successfully analysed!")

    except Exception as exc:

        st.error(f"Analysis failed: {exc}")


# ==================================================
# DISPLAY ANALYSIS
# ==================================================

if (
    "previous_data" in st.session_state
    and "current_data" in st.session_state
):

    previous = st.session_state["previous_data"]
    current = st.session_state["current_data"]

    st.divider()

    # ==============================================
    # STEP 2 - REVIEW AND CORRECT BILL DETAILS
    # ==============================================

    st.markdown('<div class="volt-feature-tag">02 / VERIFY THE DATA</div>', unsafe_allow_html=True)
    st.header("Review extracted details")

    st.warning(
        "Check the extracted values carefully. "
        "You can manually correct any incorrect information."
    )

    def review_bill(data, title, prefix):

        st.subheader(title)

        fields = [
            ("bill_number", "Bill Number"),
            ("billing_period", "Billing Period"),
            ("units_consumed", "Units Consumed (kWh)"),
            ("bill_amount", "Bill Amount (₹)"),
            ("previous_reading", "Previous Meter Reading"),
            ("current_reading", "Current Meter Reading"),
            ("energy_charge", "Energy Charge (₹)"),
            ("fixed_charge", "Fixed Charge (₹)"),
            (
                "taxes_and_other_charges",
                "Taxes and Other Charges (₹)"
            ),
            ("meter_reading_type", "Meter Reading Type")
        ]

        edited = dict(data)

        for key, label in fields:

            value = data.get(key)

            if key in [
                "bill_number",
                "billing_period",
                "meter_reading_type"
            ]:

                edited[key] = st.text_input(
                    label,
                    value="" if value is None else str(value),
                    key=f"{prefix}_{key}"
                ) or None

            else:

                number = as_number(value)

                edited[key] = st.number_input(
                    label,
                    min_value=0.0,
                    value=float(number or 0.0),
                    step=1.0,
                    key=f"{prefix}_{key}"
                )

                if value is None and edited[key] == 0:
                    edited[key] = None

        return edited

    col1, col2 = st.columns(2)

    with col1:
        previous = review_bill(
            previous,
            "Previous Bill",
            "prev"
        )

    with col2:
        current = review_bill(
            current,
            "Current Bill",
            "curr"
        )

    st.session_state["previous_data"] = previous
    st.session_state["current_data"] = current

    # ==============================================
    # STEP 3 - BILL COMPARISON
    # ==============================================

    comparison = compare_bills(previous, current)

    st.divider()

    st.markdown('<div class="volt-feature-tag">03 / YOUR BILL INSIGHTS</div>', unsafe_allow_html=True)
    st.header("Electricity bill comparison")

    metric1, metric2, metric3 = st.columns(3)

    metric1.metric(
        "Previous Bill Amount",
        money(as_number(previous.get("bill_amount")))
    )

    metric2.metric(
        "Current Bill Amount",
        money(as_number(current.get("bill_amount"))),
        delta=(
            None
            if comparison["amount_change_pct"] is None
            else f'{comparison["amount_change_pct"]:+.2f}%'
        )
    )

    metric3.metric(
        "Consumption Change",
        (
            "Unavailable"
            if comparison["unit_change_pct"] is None
            else f'{comparison["unit_change_pct"]:+.2f}%'
        )
    )

    chart_data = pd.DataFrame([
        {
            "Bill": "Previous Bill",
            "Units": as_number(previous.get("units_consumed")) or 0,
            "Amount": as_number(previous.get("bill_amount")) or 0
        },
        {
            "Bill": "Current Bill",
            "Units": as_number(current.get("units_consumed")) or 0,
            "Amount": as_number(current.get("bill_amount")) or 0
        }
    ])

    chart1, chart2 = st.columns(2)

    with chart1:

        st.plotly_chart(
            px.bar(
                chart_data,
                x="Bill",
                y="Units",
                title="Electricity Consumption Comparison",
                text_auto=True,
                color_discrete_sequence=["#D96C91"]
            ),
            use_container_width=True
        )

    with chart2:

        st.plotly_chart(
            px.bar(
                chart_data,
                x="Bill",
                y="Amount",
                title="Electricity Bill Amount Comparison",
                text_auto=True,
                color_discrete_sequence=["#D96C91"]
            ),
            use_container_width=True
        )

    st.subheader("Detailed Comparison")

    st.write(
        "**Unit Difference:**",
        comparison["unit_difference"]
    )

    st.write(
        "**Bill Amount Difference:**",
        money(comparison["amount_difference"])
    )

    st.write(
        "**Previous Effective Cost per Unit:**",
        money(comparison["previous_effective_rate"])
    )

    st.write(
        "**Current Effective Cost per Unit:**",
        money(comparison["current_effective_rate"])
    )

    st.write(
        "**Effective Cost Change:**",
        (
            "Not enough data"
            if comparison["effective_rate_change_pct"] is None
            else f'{comparison["effective_rate_change_pct"]:+.2f}%'
        )
    )

    # ==============================================
    # METER READING VERIFICATION
    # ==============================================

    meter_result = st.session_state.get("meter_result")

    if meter_result:

        st.divider()

        st.header("Step 3A — Meter Reading Verification")

        meter_value = as_number(
            meter_result.get("meter_reading")
        )

        billed_reading = as_number(
            current.get("current_reading")
        )

        if meter_value is not None and billed_reading is not None:

            difference = meter_value - billed_reading

            m1, m2, m3 = st.columns(3)

            m1.metric(
                "Bill Reading",
                f"{billed_reading:,.2f}"
            )

            m2.metric(
                "Photograph Reading",
                f"{meter_value:,.2f}"
            )

            m3.metric(
                "Difference",
                f"{difference:+,.2f}"
            )

            meter_chart = pd.DataFrame({
                "Source": [
                    "Electricity Bill",
                    "Meter Photograph"
                ],
                "Reading": [
                    billed_reading,
                    meter_value
                ]
            })

            st.plotly_chart(
                px.bar(
                    meter_chart,
                    x="Source",
                    y="Reading",
                    title="Meter Reading Verification",
                    text_auto=True,
                    color_discrete_sequence=["#D96C91"]
                ),
                use_container_width=True
            )

            if abs(difference) < 0.01:
                st.success("The readings match.")
            else:
                st.warning(
                    "The readings differ. Check the photograph date, "
                    "meter number and bill reading."
                )

        else:
            st.warning(
                "Unable to compare readings. "
                "Check the extracted meter values."
            )

        with st.expander("View Meter Extraction Details"):
            st.json(meter_result)

    # ==============================================
    # FEATURE 3 - NEXT BILL ESTIMATOR
    # ==============================================

    st.divider()

    st.markdown('<div class="volt-feature-tag">04 / LOOK AHEAD</div>', unsafe_allow_html=True)
    st.header("🔮 Next bill estimator")

    st.write(
        "Predict your next electricity consumption and "
        "approximate bill amount using your previous bills."
    )

    estimate = estimate_next_bill(previous, current)

    if estimate is not None:

        e1, e2 = st.columns(2)

        e1.metric(
            "Estimated Next Month Units",
            f'{estimate["estimated_units"]:,.2f} kWh'
        )

        e2.metric(
            "Estimated Next Month Bill",
            money(estimate["estimated_amount"])
        )

        st.info(
            f'Most recent consumption change: '
            f'{estimate["unit_difference"]:+,.2f} kWh'
        )

        estimate_data = pd.DataFrame({
            "Month": [
                "Previous Bill",
                "Current Bill",
                "Estimated Next Bill"
            ],
            "Units": [
                as_number(previous.get("units_consumed")),
                as_number(current.get("units_consumed")),
                estimate["estimated_units"]
            ]
        })

        st.plotly_chart(
            px.bar(
                estimate_data,
                x="Month",
                y="Units",
                title="Electricity Consumption Forecast",
                text_auto=True,
                color_discrete_sequence=["#D96C91"]
            ),
            use_container_width=True
        )

        st.caption(
            "The estimate repeats the most recent consumption change "
            "and applies the current effective bill amount per unit."
        )

        st.warning(
            "This is an approximate projection, not an official tariff "
            "calculation. Actual bills may differ because of tariff slabs, "
            "billing days, fixed charges, taxes, arrears and credits."
        )

    else:

        st.info(
            "Insufficient data to estimate the next bill. "
            "Check the units consumed and bill amount."
        )

    # ==============================================
    # FEATURE 4 - AI SAVING ADVISOR
    # ==============================================

    st.divider()

    st.markdown('<div class="volt-feature-tag">05 / SMARTER ENERGY</div>', unsafe_allow_html=True)
    st.header("💡 AI electricity saving advisor")

    st.write(
        "Get practical electricity-saving recommendations "
        "generated by Gemini based on your bill information."
    )

    if st.button(
        "Generate AI Saving Suggestions",
        type="primary",
        key="saving_advisor_button"
    ):

        try:

            with st.spinner(
                "VoltSense AI is analysing your electricity usage..."
            ):

                advice = generate_saving_advice(
                    client,
                    previous,
                    current,
                    comparison
                )

            st.session_state["saving_advice"] = advice

        except Exception as exc:

            st.error(
                f"Could not generate saving suggestions: {exc}"
            )

    if st.session_state.get("saving_advice"):

        st.markdown(
            st.session_state["saving_advice"]
        )

        st.success(
            "Your electricity-saving recommendations are ready!"
        )

    # ==============================================
    # STEP 4 - AI BILL INVESTIGATION
    # ==============================================

    st.divider()

    st.markdown('<div class="volt-feature-tag">06 / INVESTIGATE</div>', unsafe_allow_html=True)
    st.header("🤖 AI bill investigation")

    if st.button(
        "Generate AI Bill Explanation",
        type="primary"
    ):

        try:

            with st.spinner(
                "Gemini is investigating your electricity bill..."
            ):

                explanation = investigate(
                    client,
                    previous,
                    current,
                    comparison
                )

            st.session_state["explanation"] = explanation

        except Exception as exc:

            st.error(f"Investigation failed: {exc}")

    if st.session_state.get("explanation"):

        st.markdown(
            st.session_state["explanation"]
        )

        # ==========================================
        # STEP 5 - COMPLAINT ASSISTANT
        # ==========================================

        st.divider()

        st.markdown('<div class="volt-feature-tag">07 / TAKE ACTION</div>', unsafe_allow_html=True)
        st.header("📝 Complaint assistant")

        complaint = f"""
Subject: Request for Electricity Bill Verification

Dear Electricity Department,

I request verification of my recent electricity bill.

Previous Bill Amount: {money(as_number(previous.get('bill_amount')))}
Current Bill Amount: {money(as_number(current.get('bill_amount')))}

Previous Units: {as_number(previous.get('units_consumed'))}
Current Units: {as_number(current.get('units_consumed'))}

Previous Billing Period: {previous.get('billing_period')}
Current Billing Period: {current.get('billing_period')}

Please verify the meter readings, billing period, applicable
tariff, fixed charges, taxes and any arrears or adjustments.

Kindly provide an itemised explanation and correct the bill
if an error is confirmed.

Thank you.

Consumer Name: {current.get('consumer_name') or '[Your Name]'}
Consumer Number: [Enter Consumer Number]
Contact Details: [Enter Contact Details]
"""

        st.text_area(
            "Review and Edit Complaint",
            complaint,
            height=260
        )

        st.download_button(
            "Download Complaint Draft",
            complaint,
            file_name="voltsense_complaint.txt",
            mime="text/plain"
        )

    # ==============================================
    # SOURCE DATA
    # ==============================================

    with st.expander("View Extracted Bill Source Data"):

        st.subheader("Previous Bill")
        st.json(previous)

        st.subheader("Current Bill")
        st.json(current)

# ==================================================
# NEW FEATURE 5 - SMART USAGE INVESTIGATOR
# ==================================================

st.divider()

st.markdown("""
<div class="volt-feature-banner">
    <div class="volt-feature-tag">VOLTSENSE INTELLIGENCE LAB · FEATURE 05</div>
    <h2>🔍 Smart Usage Investigator</h2>
    <div class="volt-feature-note">
        Estimate appliance-wise electricity usage, discover major contributors
        and explore practical ways to reduce consumption.
    </div>
</div>
""", unsafe_allow_html=True)

st.caption(
    "This calculator uses the appliance power rating you select or enter. "
    "It provides estimates, not actual measurements from your electricity meter."
)

appliance_presets = {
    "LED bulb": 10,
    "Ceiling fan": 75,
    "Television": 100,
    "Refrigerator (average running estimate)": 150,
    "Laptop": 65,
    "Washing machine (average while running)": 500,
    "Air conditioner (illustrative)": 1500,
    "Water heater / geyser": 2000,
    "Microwave": 1200,
    "Custom appliance": 100
}

with st.container(border=True):
    st.subheader("⚙️ Configure your household appliances")
    st.write("Add appliances one by one. You can change the wattage and usage pattern.")
    with st.form("smart_usage_form", clear_on_submit=False):
        appliance_count = st.number_input(
            "How many different appliance types do you want to estimate?",
            min_value=1, max_value=8, value=3, step=1
        )
        appliance_rows = []
        for i in range(int(appliance_count)):
            st.markdown(f"**Appliance {i + 1}**")
            c1, c2, c3, c4 = st.columns([1.5, 1, 1, 1])
            with c1:
                appliance_name = st.selectbox(
                    "Appliance",
                    list(appliance_presets.keys()),
                    key=f"usage_name_{i}"
                )
            with c2:
                watts = st.number_input(
                    "Power (W)",
                    min_value=1, max_value=10000,
                    value=appliance_presets[appliance_name],
                    step=10, key=f"usage_watts_{i}"
                )
            with c3:
                hours = st.number_input(
                    "Hours/day", min_value=0.0, max_value=24.0,
                    value=4.0, step=0.5, key=f"usage_hours_{i}"
                )
            with c4:
                quantity = st.number_input(
                    "Quantity", min_value=1, max_value=100,
                    value=1, step=1, key=f"usage_qty_{i}"
                )
            appliance_rows.append({
                "Appliance": appliance_name,
                "Power (W)": float(watts),
                "Hours/day": float(hours),
                "Quantity": int(quantity)
            })

        usage_days = st.number_input(
            "Days in the month", min_value=1, max_value=31,
            value=30, step=1
        )

        current_bill_for_rate = None
        if "current_data" in st.session_state:
            current_bill_for_rate = as_number(
                st.session_state["current_data"].get("bill_amount")
            )
        current_units_for_rate = None
        if "current_data" in st.session_state:
            current_units_for_rate = as_number(
                st.session_state["current_data"].get("units_consumed")
            )

        default_rate = (
            current_bill_for_rate / current_units_for_rate
            if current_bill_for_rate is not None
            and current_units_for_rate is not None
            and current_units_for_rate > 0
            else 7.0
        )
        estimated_rate = st.number_input(
            "Estimated cost per unit (₹/kWh)",
            min_value=0.0, max_value=100.0,
            value=float(round(default_rate, 2)), step=0.25
        )
        calculate_usage = st.form_submit_button(
            "⚡ Investigate My Household Usage",
            type="primary",
            use_container_width=True
        )

    if calculate_usage:
        usage_df = pd.DataFrame(appliance_rows)
        usage_df["Monthly Units (kWh)"] = (
            usage_df["Power (W)"]
            * usage_df["Hours/day"]
            * usage_df["Quantity"]
            * float(usage_days)
            / 1000
        )
        usage_df["Estimated Cost (₹)"] = (
            usage_df["Monthly Units (kWh)"] * float(estimated_rate)
        )
        st.session_state["usage_investigation"] = {
            "data": usage_df.to_dict(orient="records"),
            "days": int(usage_days),
            "rate": float(estimated_rate)
        }

if "usage_investigation" in st.session_state:
    usage_state = st.session_state["usage_investigation"]
    usage_df = pd.DataFrame(usage_state["data"])
    total_units = float(usage_df["Monthly Units (kWh)"].sum())
    total_cost = float(usage_df["Estimated Cost (₹)"].sum())

    st.subheader("📊 Your Usage Investigation Results")
    u1, u2, u3 = st.columns(3)
    u1.metric("Estimated monthly usage", f"{total_units:,.2f} kWh")
    u2.metric("Estimated monthly cost", money(total_cost))
    u3.metric("Appliance types analysed", len(usage_df))

    chart_col, insight_col = st.columns([1.3, 1])
    with chart_col:
        usage_chart = px.bar(
            usage_df.sort_values("Monthly Units (kWh)", ascending=True),
            x="Monthly Units (kWh)",
            y="Appliance",
            orientation="h",
            title="Which appliances use the most estimated energy?",
            text_auto=".2f",
            color="Monthly Units (kWh)",
            color_continuous_scale=["#754052", "#D96C91", "#F28BAE"]
        )
        st.plotly_chart(usage_chart, use_container_width=True)

    with insight_col:
        st.markdown("#### 🕵️ Investigator's findings")
        if total_units > 0:
            top_appliance = usage_df.loc[
                usage_df["Monthly Units (kWh)"].idxmax()
            ]
            share = (
                float(top_appliance["Monthly Units (kWh)"]) / total_units * 100
            )
            st.info(
                f"**Largest estimated contributor:** "
                f"{top_appliance['Appliance']} "
                f"({share:.1f}% of the appliances listed)."
            )
            st.write(
                "Review its daily operating hours and quantity first. "
                "A high estimate does not prove that the appliance is faulty."
            )
        else:
            st.info("Enter non-zero appliance usage to generate insights.")

    st.dataframe(
        usage_df.style.format({
            "Power (W)": "{:.0f}",
            "Hours/day": "{:.1f}",
            "Monthly Units (kWh)": "{:.2f}",
            "Estimated Cost (₹)": "₹{:,.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )




# ==================================================
# NEW FEATURE 6 - REGIONAL LANGUAGE AI ASSISTANT
# ==================================================

st.divider()

st.markdown("""
<div class="volt-feature-banner">
    <div class="volt-feature-tag">VOLTSENSE CONNECT · FEATURE 06</div>
    <h2>🌐 Regional Language AI Assistant</h2>
    <div class="volt-feature-note">
        Ask questions about electricity bills and receive clear explanations
        in English, Telugu or Hindi.
    </div>
</div>
""", unsafe_allow_html=True)

language_options = {
    "English": "English",
    "తెలుగు (Telugu)": "Telugu",
    "हिन्दी (Hindi)": "Hindi"
}

with st.container(border=True):
    st.subheader("💬 Talk to VoltSense AI")
    language_choice = st.selectbox(
        "Choose your preferred language",
        list(language_options.keys()),
        key="regional_language"
    )
    regional_question = st.text_area(
        "What would you like to understand?",
        placeholder=(
            "Example: Why did my electricity bill increase this month?"
        ),
        height=100,
        key="regional_question"
    )

    available_context = ""
    if "previous_data" in st.session_state and "current_data" in st.session_state:
        prev_context = st.session_state["previous_data"]
        curr_context = st.session_state["current_data"]
        comp_context = compare_bills(prev_context, curr_context)
        available_context = f"""
Previous bill data: {json.dumps(prev_context, ensure_ascii=False)}
Current bill data: {json.dumps(curr_context, ensure_ascii=False)}
Calculated comparison: {json.dumps(comp_context, ensure_ascii=False)}
"""
    else:
        st.caption(
            "You can ask a general electricity question now. "
            "Upload and analyse bills to let the assistant use your bill details."
        )

    if st.button(
        "🌍 Ask VoltSense AI",
        type="primary",
        use_container_width=True,
        key="regional_assistant_button"
    ):
        if not regional_question.strip():
            st.warning("Please enter a question first.")
        else:
            try:
                regional_prompt = f"""
You are VoltSense AI, a helpful household electricity bill assistant.

Reply ONLY in {language_options[language_choice]}.
The user asked: {regional_question}

Relevant bill context, if available:
{available_context}

Rules:
- Explain in simple, respectful, easy-to-understand language.
- Use the supplied bill data when relevant.
- Distinguish confirmed values from possible explanations.
- Never invent tariff rules, charges, readings or savings.
- If data is missing, clearly say what information is needed.
- Do not declare a bill wrong or fraudulent without evidence.
- Give practical next steps when appropriate.
- Keep the response clear and reasonably concise.
"""
                with st.spinner(
                    f"VoltSense AI is preparing your answer in {language_options[language_choice]}..."
                ):
                    regional_response = client.models.generate_content(
                        model=MODEL_NAME,
                        contents=regional_prompt,
                        config=types.GenerateContentConfig(temperature=0.3)
                    )
                st.session_state["regional_response"] = regional_response.text or (
                    "The assistant could not generate a response. Please try again."
                )
                st.session_state["regional_response_language"] = language_choice
            except Exception as exc:
                st.error(f"Regional assistant could not respond: {exc}")

    if st.session_state.get("regional_response"):
        st.markdown("#### ✨ VoltSense AI response")
        st.caption(
            f"Response language: {st.session_state.get('regional_response_language', 'English')}"
        )
        st.markdown(st.session_state["regional_response"])
        st.download_button(
            "⬇️ Download this explanation",
            data=st.session_state["regional_response"],
            file_name="voltsense_regional_explanation.txt",
            mime="text/plain"
        )
