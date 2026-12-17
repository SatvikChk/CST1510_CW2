
import streamlit as st
import pandas as pd

from app_model.db import connect_db
from app_model.records import load_data, get_all_records

st.set_page_config(page_title="Data Dashboard", page_icon=":bar_chart:", layout="wide")

conn = connect_db()

st.title("Earthquake Data Dashboard")

if not st.session_state.get("logged_in", False):
    st.warning("Please log in to see this page")
    st.stop()

st.success("You are logged in")

# Retrieve records from SQLite
df = get_all_records(conn)

# Convert numerical columns
df["mag"] = pd.to_numeric(df["mag"], errors="coerce")
df["depth_km"] = pd.to_numeric(df["depth_km"], errors="coerce")
df["significance"] = pd.to_numeric(df["significance"], errors="coerce")

# Sidebar filters
st.sidebar.header("Filter Earthquake Records")

# Magnitude filter
min_mag = float(df["mag"].min())
max_mag = float(df["mag"].max())

magnitude = st.sidebar.slider(
    "Magnitude",
    min_value=min_mag,
    max_value=max_mag,
    value=(min_mag, max_mag)
)

# Significance filter
min_sig = int(df["significance"].min())
max_sig = int(df["significance"].max())

significance = st.sidebar.slider(
    "Significance",
    min_value=min_sig,
    max_value=max_sig,
    value=(min_sig, max_sig)
)

# Location search
location = st.sidebar.text_input("Search by location")

# Depth filter
min_depth = float(df["depth_km"].min())
max_depth = float(df["depth_km"].max())

depth = st.sidebar.slider(
    "Depth (km)",
    min_value=min_depth,
    max_value=max_depth,
    value=(min_depth, max_depth)
)

# Tsunami filter
tsunami = st.sidebar.selectbox(
    "Tsunami",
    ["All", "Yes", "No"]
)

# Apply filters
filtered_df = df.copy()

# Magnitude filter
filtered_df = filtered_df[
    filtered_df["mag"].between(
        magnitude[0], magnitude[1]
    )
]

# Significance filter
filtered_df = filtered_df[
    filtered_df["significance"].between(
        significance[0], significance[1]
    )
]

# Depth filter
filtered_df = filtered_df[
    filtered_df["depth_km"].between(
        depth[0], depth[1]
    )
]

# Location filter
if location:
    filtered_df = filtered_df[
        filtered_df["place"].str.contains(
            location, case=False, na=False
        )
    ]

# Tsunami filter
if tsunami == "Yes":
    filtered_df = filtered_df[
        filtered_df["tsunami"] == 1
    ]

elif tsunami == "No":
    filtered_df = filtered_df[
        filtered_df["tsunami"] == 0
    ]

# Display results
st.subheader("Earthquake Records")

st.metric(
    "Total matching earthquakes",
    len(filtered_df)
)

st.dataframe(
    filtered_df,
    use_container_width=True
)

st.subheader("Earthquake Visualisations")

if not filtered_df.empty:

    col1, col2 = st.columns(2)

    # Graph 1: Earthquakes by magnitude
    with col1:
        st.markdown("### Earthquakes by Magnitude")

        magnitude_groups = pd.cut(
            filtered_df["mag"],
            bins=[0, 2, 4, 6, 8, 10],
            labels=["0-2", "2-4", "4-6", "6-8", "8-10"],
            include_lowest=True
        )

        magnitude_counts = (
            magnitude_groups.value_counts(sort=False)
            .rename_axis("Magnitude Range")
            .to_frame("Earthquake Count")
        )

        st.bar_chart(
            magnitude_counts,
            x_label="Magnitude Range",
            y_label="Number of Earthquakes",
            use_container_width=True
        )

    # Graph 2: Earthquakes by depth
    with col2:
        st.markdown("### Earthquakes by Depth")

        depth_groups = pd.cut(
            filtered_df["depth_km"],
            bins=[0, 70, 300, 700],
            labels=["Shallow", "Intermediate", "Deep"],
            include_lowest=True
        )

        depth_counts = (
            depth_groups.value_counts(sort=False)
            .rename_axis("Depth Category")
            .to_frame("Earthquake Count")
        )

        st.bar_chart(
            depth_counts,
            x_label="Earthquake Depth Category",
            y_label="Number of Earthquakes",
            use_container_width=True
        )

else:
    st.warning("No earthquakes match your selected filters.")

conn.close()
