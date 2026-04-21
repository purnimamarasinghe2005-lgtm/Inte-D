import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(
    page_title="ResetU Insights Prototype",
    page_icon="📊",
    layout="centered"
)

# -----------------------------
# Styling
# -----------------------------
st.markdown("""
<style>
.stApp {
    background-color: #f3f6f8;
}
.block-container {
    max-width: 850px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}
.big-card {
    background: #eaf4f8;
    border-radius: 24px;
    padding: 1.2rem 1.2rem 0.6rem 1.2rem;
    margin-bottom: 1.2rem;
    box-shadow: 0 6px 18px rgba(0,0,0,0.08);
}
.white-card {
    background: #ffffff;
    border-radius: 24px;
    padding: 1.2rem 1.2rem 0.6rem 1.2rem;
    margin-bottom: 1.2rem;
    box-shadow: 0 6px 18px rgba(0,0,0,0.08);
}
.small-green {
    background: #eaf7ef;
    border-radius: 22px;
    padding: 1rem;
    box-shadow: 0 6px 18px rgba(0,0,0,0.08);
}
.small-warm {
    background: #fff6e9;
    border-radius: 22px;
    padding: 1rem;
    box-shadow: 0 6px 18px rgba(0,0,0,0.08);
}
.card-label {
    color: #6f7d95;
    font-size: 1rem;
    margin-bottom: 0.2rem;
}
.card-value {
    color: #2f3b52;
    font-size: 2.2rem;
    font-weight: 700;
    line-height: 1.1;
}
.small-title {
    color: #2f3b52;
    font-size: 2rem;
    font-weight: 700;
    margin: 0;
}
.small-sub {
    color: #6f7d95;
    font-size: 0.95rem;
    margin-top: 0.3rem;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Load data
# -----------------------------
df = pd.read_csv("checkins.csv")
df["date"] = pd.to_datetime(df["date"])
df["day"] = df["date"].dt.strftime("%a")

# -----------------------------
# Calculations
# -----------------------------
overall_wellbeing = round(df["wellbeing_score"].mean(), 1)
avg_screen_time = round(df["screen_time_hours"].mean(), 1)

peak_row = df.loc[df["notifications"].idxmax()]
peak_notifications_day = peak_row["date"].strftime("%a")

best_focus_window = (
    df.groupby("focus_window", as_index=False)["focus_score"]
    .mean()
    .sort_values("focus_score", ascending=False)
    .iloc[0]["focus_window"]
)

# -----------------------------
# Header
# -----------------------------
st.markdown(
    "<h1 style='color:#2f3b52; margin-bottom:0.1rem;'>Insights</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='color:#6f7d95; font-size:1.15rem; margin-top:0;'>Your wellbeing patterns this week</p>",
    unsafe_allow_html=True
)

# -----------------------------
# Overall Wellbeing card
# -----------------------------
st.markdown('<div class="big-card">', unsafe_allow_html=True)
st.markdown('<div class="card-label">Overall Well-being</div>', unsafe_allow_html=True)
st.markdown(f'<div class="card-value">{overall_wellbeing}/10</div>', unsafe_allow_html=True)

fig_line = px.line(
    df,
    x="day",
    y="wellbeing_score",
    markers=True
)
fig_line.update_traces(
    line=dict(color="#5f93c6", width=4),
    marker=dict(size=11, color="#5f93c6")
)
fig_line.update_layout(
    margin=dict(l=10, r=10, t=10, b=10),
    plot_bgcolor="#eaf4f8",
    paper_bgcolor="#eaf4f8",
    showlegend=False,
    xaxis_title=None,
    yaxis_title=None,
    yaxis=dict(visible=False, range=[0, 10]),
    xaxis=dict(showgrid=False),
    height=260
)
st.plotly_chart(fig_line, use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# Screen Time card
# -----------------------------
st.markdown('<div class="white-card">', unsafe_allow_html=True)
st.markdown('<div class="card-label">Screen Time</div>', unsafe_allow_html=True)
st.markdown(f'<div class="card-value">{avg_screen_time} hrs/day</div>', unsafe_allow_html=True)

fig_bar = px.bar(
    df,
    x="day",
    y="screen_time_hours"
)
fig_bar.update_traces(marker_color="#72c7c8")
fig_bar.update_layout(
    margin=dict(l=10, r=10, t=10, b=10),
    plot_bgcolor="#ffffff",
    paper_bgcolor="#ffffff",
    showlegend=False,
    xaxis_title=None,
    yaxis_title=None,
    yaxis=dict(visible=False),
    xaxis=dict(showgrid=False),
    height=260
)
st.plotly_chart(fig_bar, use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# Bottom insight cards
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    st.markdown(
        f"""
        <div class="small-green">
            <div class="card-label">Best focus time</div>
            <p class="small-title">{best_focus_window}</p>
            <p class="small-sub">Best focus time</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        f"""
        <div class="small-warm">
            <div class="card-label">Peak notifications</div>
            <p class="small-title">{peak_notifications_day}</p>
            <p class="small-sub">Peak notifications</p>
        </div>
        """,
        unsafe_allow_html=True
    )
