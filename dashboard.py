from pathlib import Path
import json
import pandas as pd
import streamlit as st
st.set_page_config(page_title="SentinelLog", layout="wide")
st.title("SentinelLog | Security dashboard")
st.caption("Lab prototype - simulated containment only")
path = Path(__file__).with_name("alerts.json")
if st.button("Refresh alerts"):
    st.rerun()
try:
    alerts = json.loads(path.read_text(encoding="utf-8"))
except FileNotFoundError:
    st.warning("Run detector.py first.")
    st.stop()
except (ValueError, OSError):
    st.error("Cannot read alerts. Try again.")
    st.stop()
a, b, c = st.columns(3)
a.metric("Alerts", len(alerts))
b.metric("Unique sources", len({x["ip"] for x in alerts}))
c.metric("Real blocks", 0)
if not alerts:
    st.info("No alerts matched the detection rule.")
else:
    df = pd.DataFrame(alerts)
    st.subheader("Security incidents")
    st.dataframe(df, hide_index=True)
    st.subheader("Alerts by source IP")
    st.bar_chart(df.groupby("ip").size())
    st.subheader("Alerts over time")
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    trend = df.set_index("timestamp").resample("min").size()
    st.line_chart(trend)