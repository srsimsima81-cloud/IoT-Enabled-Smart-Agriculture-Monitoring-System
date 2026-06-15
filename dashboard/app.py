import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="AgriSense AI",
    page_icon="🌱",
    layout="wide"
)

# ======================
# FUTURISTIC CSS
# ======================

st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;700;800&display=swap" rel="stylesheet">

<style>

html, body, [class*="css"] {
    font-family: 'Orbitron', sans-serif;
}

/* Main Background */
.stApp{
    background: linear-gradient(
        135deg,
        #050816 0%,
        #0F172A 50%,
        #071426 100%
    );
}

/* Hide Streamlit Menu */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* Title */
.main-title{
    text-align:center;
    font-size:32px;
    font-weight:800;
    color:#FFFFFF;
    white-space:nowrap;
    overflow:hidden;
    text-shadow:
        0 0 10px #22C55E,
        0 0 20px #22C55E,
        0 0 40px #22C55E;
    margin-bottom:25px;
}

/* Section Headings */
.section-title{
    color:#00E5FF;
    font-size:20px;
    font-weight:700;
    text-shadow:0 0 10px #00E5FF;
}

/* KPI Cards */
.card{
    background: rgba(15,23,42,0.75);
    border:1px solid rgba(34,197,94,0.4);
    backdrop-filter: blur(12px);
    border-radius:18px;
    padding:18px;
    text-align:center;
    box-shadow:
        0 0 10px rgba(34,197,94,0.2),
        0 0 20px rgba(34,197,94,0.15);
}

.metric-label{
    color:#94A3B8;
    font-size:14px;
}

.metric-value{
    color:#22C55E;
    font-size:28px;
    font-weight:800;
    text-shadow:0 0 12px #22C55E;
}

/* Dataframe */
[data-testid="stDataFrame"]{
    border-radius:15px;
    overflow:hidden;
}

/* Alert Box */
.alert-box{
    background:#111827;
    border-left:5px solid #FACC15;
    padding:15px;
    border-radius:10px;
    color:white;
    font-weight:600;
    box-shadow:0 0 10px #FACC15;
}

</style>
""", unsafe_allow_html=True)

# ======================
# TITLE
# ======================

st.markdown(
    """
    <div class='main-title'>
    🌱 AgriSense AI - IoT-Enabled Smart Agriculture Monitoring System 🚜
    </div>
    """,
    unsafe_allow_html=True
)

# ======================
# LOAD DATA
# ======================

df = pd.read_csv("data/sensor_data.csv")

latest = df.iloc[-1]

# ======================
# KPI SECTION
# ======================

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown(
        f"""
        <div class="card">
        <div class="metric-label">SOIL</div>
        <div class="metric-value">{latest['soil_moisture']}%</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        f"""
        <div class="card">
        <div class="metric-label">TEMP</div>
        <div class="metric-value">{latest['temperature']}°C</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        f"""
        <div class="card">
        <div class="metric-label">HUMIDITY</div>
        <div class="metric-value">{latest['humidity']}%</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col4:
    st.markdown(
        f"""
        <div class="card">
        <div class="metric-label">LIGHT</div>
        <div class="metric-value">{latest['light']}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col5:
    st.markdown(
        f"""
        <div class="card">
        <div class="metric-label">WATER</div>
        <div class="metric-value">{latest['water_level']}%</div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("<br>", unsafe_allow_html=True)

# ======================
# ALERT PANEL
# ======================

if latest["alert"] != "NORMAL":
    st.markdown(
        f"""
        <div class="alert-box">
        ⚠ ALERT STATUS : {latest['alert']}
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("<br>", unsafe_allow_html=True)

# ======================
# CHARTS
# ======================

col1, col2 = st.columns(2)

with col1:
    st.markdown("<div class='section-title'>🌱 Soil Moisture Trend</div>", unsafe_allow_html=True)
    st.line_chart(df["soil_moisture"])

    st.markdown("<div class='section-title'>💧 Water Level Trend</div>", unsafe_allow_html=True)
    st.line_chart(df["water_level"])

with col2:
    st.markdown("<div class='section-title'>🌡 Temperature Trend</div>", unsafe_allow_html=True)
    st.line_chart(df["temperature"])

    st.markdown("<div class='section-title'>💨 Humidity Trend</div>", unsafe_allow_html=True)
    st.line_chart(df["humidity"])

st.markdown("<br>", unsafe_allow_html=True)

# ======================
# PUMP STATUS
# ======================

pump_color = "#22C55E" if latest["pump"] == "ON" else "#EF4444"

st.markdown(
    f"""
    <div style="
    text-align:center;
    padding:20px;
    border-radius:15px;
    background:#111827;
    border:1px solid {pump_color};
    box-shadow:0 0 20px {pump_color};
    ">
    <h2 style="color:{pump_color}; margin:0;">
    🚰 PUMP STATUS : {latest['pump']}
    </h2>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("<br>", unsafe_allow_html=True)

# ======================
# LIVE DATA TABLE
# ======================

st.markdown(
    "<div class='section-title'>📊 LIVE SENSOR DATA</div>",
    unsafe_allow_html=True
)

st.dataframe(
    df.tail(20),
    use_container_width=True,
    height=400
)