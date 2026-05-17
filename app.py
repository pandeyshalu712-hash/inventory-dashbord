import streamlit as st
import pandas as pd

# Load data
df = pd.read_csv("assets.csv")

# Page setup
st.set_page_config(page_title="Digital Asset Management", layout="wide")
st.title("📦 Digital Asset Management Dashboard")

import altair as alt

col1, col2, col3 = st.columns(3)

# Asset Status Distribution
status_chart = alt.Chart(df).mark_bar().encode(
    x='Status', y='Quantity', color='Status'
).properties(title="Asset Status Distribution")
col1.altair_chart(status_chart, use_container_width=True)

# Assets by Location
location_chart = alt.Chart(df).mark_bar().encode(
    x='Location', y='Quantity', color='Location'
).properties(title="Assets by Location")
col2.altair_chart(location_chart, use_container_width=True)

# Status Breakdown Pie
status_pie = alt.Chart(df).mark_arc().encode(
    theta='Quantity',
    color='Status',
).properties(title="Status Breakdown")
col3.altair_chart(status_pie, use_container_width=True)

st.subheader("Asset Overview")

# Filters
status_filter = st.selectbox("Filter by Status", ["All"] + df["Status"].unique().tolist())
location_filter = st.selectbox("Filter by Location", ["All"] + df["Location"].unique().tolist())

filtered_df = df.copy()
if status_filter != "All":
    filtered_df = filtered_df[filtered_df["Status"] == status_filter]
if location_filter != "All":
    filtered_df = filtered_df[filtered_df["Location"] == location_filter]

# KPI Summary
total_items = filtered_df["Quantity"].sum()
total_types = len(filtered_df)
available_items = filtered_df[filtered_df["Status"] == "Available"]["Quantity"].sum()

st.markdown(f"**Total Asset Types:** {total_types} | **Total Quantity:** {total_items} | **Available Units:** {available_items}")

# Display inventory cards
cols = st.columns(3)
for i, (_, row) in enumerate(filtered_df.iterrows()):
    with cols[i % 3]:
        st.image(row["Image"], width=200)
        st.subheader(row["Item"])
        st.write(f"**Quantity:** {row['Quantity']}")
        st.write(f"**Specs:** {row['Specs']}")
        st.write(f"**Status:** {row['Status']}")
        st.write(f"**Location:** {row['Location']}")
        st.markdown("---")

st.subheader("Update Machine Details")

item_to_update = st.selectbox("Choose a machine to update", df["Item"].unique())
current_row = df[df["Item"] == item_to_update].iloc[0]

st.write(f"**Current Location:** {current_row['Location']}")
st.write(f"**Current Status:** {current_row['Status']}")

new_location = st.text_input("Enter New Location", value=current_row["Location"])
new_status = st.selectbox("New Status", ["Available", "In Use", "Maintenance"])

if st.button("Save Changes"):
    df.loc[df["Item"] == item_to_update, "Location"] = new_location
    df.loc[df["Item"] == item_to_update, "Status"] = new_status
    df.to_csv("assets.csv", index=False)
    st.success(f"{item_to_update} updated → {new_status} at {new_location}")
