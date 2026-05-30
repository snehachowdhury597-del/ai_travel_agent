import streamlit as st
from agent.travel_agent import plan_trip

# =========================
# Page Config
# =========================

st.set_page_config(
    page_title="Yatra AI — Travel Planner",
    page_icon="🧭",
    layout="centered",
)

# =========================
# Custom CSS
# =========================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0a0a0a;
    color: #f0ece4;
}

#MainMenu, footer, header {visibility: hidden;}

.block-container {
    max-width: 780px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 3.2rem;
    font-weight: 700;
    color: #f0ece4;
    line-height: 1.1;
    margin-bottom: 0.3rem;
}

.hero-accent { color: #c9a84c; }

.hero-sub {
    font-size: 1rem;
    color: #7a7570;
    font-weight: 300;
    letter-spacing: 0.05em;
    margin-bottom: 2.5rem;
}

.gold-line {
    height: 1px;
    background: linear-gradient(to right, #c9a84c, transparent);
    margin: 2rem 0;
}

label, .stSelectbox label, .stSlider label, .stRadio label {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.12em !important;
    text-transform: uppercase !important;
    color: #7a7570 !important;
    font-weight: 500 !important;
}

.stSelectbox > div > div {
    background-color: #141414 !important;
    border: 1px solid #2a2a2a !important;
    border-radius: 6px !important;
    color: #f0ece4 !important;
}

.stSlider > div > div > div {
    background-color: #c9a84c !important;
}

.stButton > button {
    background: linear-gradient(135deg, #c9a84c, #a8892e) !important;
    color: #0a0a0a !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    border: none !important;
    border-radius: 6px !important;
    padding: 0.75rem 2rem !important;
    width: 100% !important;
    margin-top: 1.5rem !important;
}

.stButton > button:hover { opacity: 0.85 !important; }

.result-box {
    background-color: #111111;
    border: 1px solid #2a2a2a;
    border-left: 3px solid #c9a84c;
    border-radius: 8px;
    padding: 2rem;
    font-family: 'DM Sans', sans-serif;
    font-size: 0.95rem;
    line-height: 1.8;
    color: #d4cfc8;
    white-space: pre-wrap;
    margin-top: 1.5rem;
}

.tag {
    display: inline-block;
    background: #1a1a1a;
    border: 1px solid #2a2a2a;
    border-radius: 20px;
    padding: 0.2rem 0.8rem;
    font-size: 0.75rem;
    color: #7a7570;
    margin-right: 0.4rem;
    letter-spacing: 0.05em;
}
</style>
""", unsafe_allow_html=True)

# =========================
# Hero
# =========================

st.markdown("""
<div class='hero-title'>
    Plan your journey<br>
    <span class='hero-accent'>across India.</span>
</div>
<div class='hero-sub'>AI-powered itineraries — flights, hotels, weather & more</div>
<div class='tag'>✈ Flights</div>
<div class='tag'>🏨 Hotels</div>
<div class='tag'>🌤 Weather</div>
<div class='tag'>🗺 Itinerary</div>
<div class='tag'>💰 Budget</div>
""", unsafe_allow_html=True)

st.markdown("<div class='gold-line'></div>", unsafe_allow_html=True)

# =========================
# Inputs
# =========================

CITIES = [
    "Hyderabad", "Delhi", "Mumbai", "Bangalore",
    "Chennai", "Kolkata", "Goa", "Jaipur", "Pune"
]

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox("Departing From", CITIES, index=0)

with col2:
    destination = st.selectbox("Travelling To", CITIES, index=1)

col3, col4 = st.columns(2)

with col3:
    days = st.slider("Trip Duration (Days)", min_value=1, max_value=7, value=3)

with col4:
    flight_pref = st.radio(
        "Flight Preference",
        options=["Cheapest", "Fastest"],
        horizontal=True,
    )

# =========================
# Plan Button
# =========================

if st.button("Generate My Itinerary"):

    if source == destination:
        st.error("Source and destination cannot be the same city.")

    else:
        pref = flight_pref.lower()
        query = (
            f"Plan a {days} day trip from {source} to {destination}. "
            f"I prefer the {pref} flight option."
        )

        with st.spinner("Crafting your itinerary..."):
            result = plan_trip(query)

        st.markdown("<div class='gold-line'></div>", unsafe_allow_html=True)
        st.markdown(
            f"<div class='result-box'>{result}</div>",
            unsafe_allow_html=True
        )

# =========================
# Footer
# =========================

st.markdown("<div class='gold-line'></div>", unsafe_allow_html=True)
st.markdown(
    "<div style='text-align:center; color:#3a3530; font-size:0.75rem;"
    "letter-spacing:0.1em;'>Made with ❤️ by Sneha Chowdhury</div>",
    unsafe_allow_html=True
)