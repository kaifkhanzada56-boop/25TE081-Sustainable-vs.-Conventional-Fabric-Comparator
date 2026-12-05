
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Sustainable vs Conventional Fabric",
    page_icon="🌿",
    layout="wide"
)

st.title("🌿 Sustainable vs. Conventional Fabric Comparator")
st.subheader("Compare Four Different Fabrics")

st.write(
    "This project compares Organic Cotton, Regular Cotton, "
    "Recycled Polyester, and Bamboo based on water use, cost, "
    "and durability."
)

data = {
    "Fabric": [
        "Organic Cotton",
        "Regular Cotton",
        "Recycled Polyester",
        "Bamboo (Viscose)"
    ],
    "Water Use": [4, 5, 1, 2],
    "Cost": [4, 2, 3, 4],
    "Durability": [4, 4, 5, 3]
}

df = pd.DataFrame(data)

st.sidebar.header("Comparison Settings")

selected = st.sidebar.multiselect(
    "Select Fabrics",
    df["Fabric"].tolist(),
    default=df["Fabric"].tolist()
)

metric = st.sidebar.selectbox(
    "Select Comparison",
    ["Water Use", "Cost", "Durability"]
)

filtered_df = df[df["Fabric"].isin(selected)]

st.header("Side-by-Side Comparison")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

if not filtered_df.empty:

    st.header(f"{metric} Comparison")

    fig = px.bar(
        filtered_df,
        x="Fabric",
        y=metric,
        color="Fabric",
        title=f"Comparison of Fabrics by {metric}",
        range_y=[0, 5.7]
    )

    st.plotly_chart(fig, use_container_width=True)

    st.header("Fabric Details")

    for _, row in filtered_df.iterrows():

        with st.expander(row["Fabric"]):

            st.write("Water Use:", row["Water Use"], "/ 5")
            st.write("Cost:", row["Cost"], "/ 5")
            st.write("Durability:", row["Durability"], "/ 5")

st.header("Key Findings")

st.markdown("""
- Organic Cotton: More sustainable farming practices.
- Regular Cotton: Affordable but requires more water.
- Recycled Polyester: Durable and requires less water.
- Bamboo: Fast-growing plant, but processing affects sustainability.
""")

st.warning(
    "Note: Scores are illustrative educational ratings, "
    "not exact scientific measurements. Water and cost scores: "
    "1 = low, 5 = high. Durability: 1 = low, 5 = high."
)

st.caption("Project Roll Number: 25TE081")
