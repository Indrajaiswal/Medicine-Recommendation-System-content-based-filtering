import streamlit as st
import pickle
import pandas as pd

# ------------------------------------
# Page Configuration
# ------------------------------------
st.set_page_config(
    page_title="Medicine Recommendation System",
    page_icon="💊",
    layout="wide"
)

# ------------------------------------
# Load Model
# ------------------------------------
medicine_dict = pickle.load(open("medicine_dict.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))

medicine_df = pd.DataFrame(medicine_dict)

# ------------------------------------
# Recommendation Function
# ------------------------------------
def recommend(medicine):

    try:
        medicine_index = medicine_df[
            medicine_df["Drug_Name"] == medicine
        ].index[0]

    except IndexError:
        return []

    distances = similarity[medicine_index]

    medicines_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended = []

    for i in medicines_list:

        recommended.append(
            medicine_df.iloc[i[0]]["Drug_Name"]
        )

    return recommended


# ------------------------------------
# Sidebar
# ------------------------------------
st.sidebar.title("💊 Medicine Recommendation System")

st.sidebar.info(
    """
This project recommends medicines based on
their textual similarity using a
Content-Based Recommendation System.
"""
)

# ------------------------------------
# Main Page
# ------------------------------------
st.title("💊 Medicine Recommendation System")

st.write(
    "Select a medicine to receive similar medicine recommendations."
)

selected_medicine = st.selectbox(
    "🔍 Search Medicine",
    sorted(medicine_df["Drug_Name"].unique())
)

# ------------------------------------
# Recommendation Button
# ------------------------------------
if st.button("Recommend"):

    recommendations = recommend(selected_medicine)

    if len(recommendations) == 0:

        st.error("No recommendations found.")

    else:

        st.subheader("Recommended Medicines")

        cols = st.columns(2)

        for idx, medicine in enumerate(recommendations):

            with cols[idx % 2]:

                st.success("💊 " + medicine)