# المكتبات وإعداد الصفحة
from pathlib import Path
import altair as alt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Appointment Attendance", page_icon="📅", layout="wide")
OUT = Path(__file__).parent / "outputs"
MIN_N = 30

# قراءة مخرجات النوتبوك
if not (OUT / "work_table.csv").exists():
    st.error("Run project2_attendance.ipynb first to create the outputs folder.")
    st.stop()
work = pd.read_csv(OUT / "work_table.csv")
log = pd.read_csv(OUT / "data_quality_log.csv")
note = (OUT / "recommendation_note.md").read_text(encoding="utf-8")


# حساب النسب لأي تقسيمة
def rates(data, col, order=None):
    t = pd.crosstab(data[col], data["outcome"]).reindex(columns=["attended", "no_show"], fill_value=0)
    if order:
        t = t.reindex([g for g in order if g in t.index])
    n = t.attended + t.no_show
    t = t[n > 0].copy()
    t["denominator"] = n[n > 0]
    p = t.attended / t.denominator
    t["rate %"] = (p * 100).round(1)
    t["± margin"] = (196 * (p * (1 - p) / t.denominator) ** 0.5).round(1)
    t["group size"] = t.denominator.lt(MIN_N).map({True: "small", False: "ok"})
    return t.reset_index().rename(columns={col: "group"})


# رسمة النسب (المجموعة الصغيرة بلون رمادي)
def show(title, t):
    st.subheader(title)
    if t.empty:
        st.info("No attended or missed appointments for this selection.")
        return
    chart = alt.Chart(t).mark_bar().encode(
        x=alt.X("group:N", sort=None, title=None),
        y=alt.Y("rate %:Q", scale=alt.Scale(domain=[0, 100]), title="Attendance rate %"),
        color=alt.Color("group size:N", scale=alt.Scale(domain=["ok", "small"], range=["#1f6f8b", "#b8b8b8"])),
        tooltip=["group", "rate %", "denominator", "± margin"],
    )
    st.altair_chart(chart, width="stretch")
    st.dataframe(t, hide_index=True, width="stretch")


# القايمة الجانبية
page = st.sidebar.radio("Page", ["Overview", "Attendance analysis", "Data quality", "Recommendations"])
st.sidebar.caption("Synthetic data. Group-level results only.")
st.title(page)

# صفحة الملخص
if page == "Overview":
    counts = work.outcome.value_counts()
    attended, missed = counts.get("attended", 0), counts.get("no_show", 0)
    base = attended + missed
    a, b, c, d = st.columns(4)
    a.metric("Valid appointments", len(work))
    b.metric("Attendance rate", f"{attended / base:.1%}")
    c.metric("No-show rate", f"{missed / base:.1%}")
    d.metric("Cancelled or rescheduled", counts.get("cancelled", 0) + counts.get("rescheduled", 0))
    st.write(f"Attendance and no-show denominator: {base} (attended + no-show).")
    st.bar_chart(counts)

# صفحة التحليل مع فلتر نوع الخدمة
elif page == "Attendance analysis":
    choice = st.selectbox("Appointment type", ["All"] + sorted(work.appt_type.unique()))
    data = work if choice == "All" else work[work.appt_type == choice]
    st.caption(f"Groups with fewer than {MIN_N} appointments are grey. Do not interpret them.")
    show("By lead time", rates(data, "lead_band", ["0-3 days", "4-7 days", "8-14 days", "15+ days"]))
    show("By time of day", rates(data, "time_band", ["Early 08-09", "Morning 09-12", "Midday 12-15", "Late 15-17"]))
    show("By appointment type (all types)", rates(work, "appt_type"))

# صفحة جودة الداتا
elif page == "Data quality":
    st.metric("Rows excluded", int(log.rows_excluded.sum()))
    st.dataframe(log, hide_index=True, width="stretch")

# صفحة التوصيات وتحميل التقرير
else:
    st.markdown(note)
    st.download_button("Download note", note, "recommendation_note.md")
