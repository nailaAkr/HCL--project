import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Hospital Dashboard",
    page_icon="🏥",
    layout="wide"
)

df = pd.read_csv("cleaned_hospital_admissions.csv")
df["admission_date"] = pd.to_datetime(df["admission_date"])

st.title("🏥 Hospital Admissions Dashboard")
st.write("Overview of hospital admissions and patient statistics")


st.sidebar.header("🔍 Filters")


department = st.sidebar.selectbox(
    "Select Department",
    ["All"] + list(df["department"].unique())
)

patient_search = st.sidebar.text_input(
    "Search Patient ID"
)

start_date, end_date = st.sidebar.date_input(
    "Select Admission Date Range",
    value=(
        df["admission_date"].min().date(),
        df["admission_date"].max().date()
    ),
    min_value=df["admission_date"].min().date(),
    max_value=df["admission_date"].max().date()
)


filtered_df = df.copy()

if department != "All":
    filtered_df = filtered_df[
        filtered_df["department"] == department
    ]

if patient_search:
    filtered_df = filtered_df[
        filtered_df["patient_id"].astype(str) == patient_search.strip()
    ]

filtered_df = filtered_df[
    (filtered_df["admission_date"].dt.date >= start_date) &
    (filtered_df["admission_date"].dt.date <= end_date)
]

st.write("Search value:", repr(patient_search))
st.write("Filtered rows:", len(filtered_df))
st.write(filtered_df[["patient_id", "department"]])


if department != "All":
    filtered_df = df[df["department"] == department]
else:
    filtered_df = df


total_patients = len(filtered_df)
average_age = filtered_df["age"].mean()
total_revenue = filtered_df["billing_amount"].sum()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="👥 Total Patients",
        value=total_patients
    )

with col2:
    st.metric(
        label="🎂 Average Patient Age",
        value=f"{average_age:.1f} years"
    )

with col3:
    st.metric(
        label="💰 Total Revenue",
        value=f"₹{total_revenue:,}"
    )

st.subheader("Patients by Department")

department_count = filtered_df["department"].value_counts()

st.bar_chart(department_count)

st.subheader("Admission Types")

admission_count = filtered_df["admission_type"].value_counts()

st.bar_chart(admission_count)


st.subheader("📈 Patient Admission Trend")

filtered_df["admission_date"] = pd.to_datetime(
    filtered_df["admission_date"]
)

daily_admissions = (
    filtered_df.groupby("admission_date")
    .size()
)

if not daily_admissions.empty:
    date_range = pd.date_range(
        start=daily_admissions.index.min(),
        end=daily_admissions.index.max(),
        freq="D"
    )

    daily_admissions = daily_admissions.reindex(
        date_range, fill_value=0
    )

st.line_chart(daily_admissions)



st.subheader("🥧 Admission Type Distribution")

admission_count = filtered_df["admission_type"].value_counts()

fig, ax = plt.subplots(facecolor="#1e1e1e")

ax.set_facecolor("#1e1e1e")

ax.pie(
    admission_count,
    labels=admission_count.index,
    autopct="%1.1f%%",
    startangle=90,
    textprops={"color": "white"},
    wedgeprops={"edgecolor": "#1e1e1e"}
)

ax.set_title(
    "Admission Types",
    color="white"
)

st.pyplot(fig)
plt.close(fig)


st.subheader("👥 Gender Distribution")

gender_count = filtered_df["gender"].value_counts()

st.bar_chart(gender_count)


st.subheader("📥 Download Patient Records")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Patient Data",
    data=csv_data,
    file_name="hospital_patient_records.csv",
    mime="text/csv"
)


st.subheader("Patient Records")

st.dataframe(filtered_df, use_container_width=True)

