import os
import requests
import pandas as pd
import streamlit as st

# URL of the backend API (backend is the name of the backend container)
BACKEND_URL = os.getenv("BACKEND_URL", "http://backend:7860")

st.title("ExtraaLearn Lead Conversion Prediction App")
st.write("Enter the details of the lead to predict whether the lead will convert to a paid customer.")

# input fields
age = st.number_input("Age", min_value=18, max_value=100, value=45)
current_occupation = st.selectbox("Current Occupation", ["Professional", "Unemployed", "Student"])
first_interaction = st.selectbox("First Interaction", ["Website", "Mobile App"])
profile_completed = st.selectbox("Profile Completed", ["High", "Medium", "Low"])
website_visits = st.number_input("Website Visits", min_value=0, max_value=100, value=3)
time_spent_on_website = st.number_input("Time Spent on Website (in seconds)", min_value=0, max_value=10000, value=600)
page_views_per_visit = st.number_input("Page Views per Visit", min_value=0.0, max_value=50.0, value=3.0)
last_activity = st.selectbox("Last Activity", ["Email Activity", "Phone Activity", "Website Activity"])
print_media_type1 = st.selectbox("Seen the ad in Newspaper?", ["No", "Yes"])
print_media_type2 = st.selectbox("Seen the ad in Magazine?", ["No", "Yes"])
digital_media = st.selectbox("Seen the ad on Digital Media?", ["No", "Yes"])
educational_channels = st.selectbox("Heard about ExtraaLearn in Educational Channels?", ["No", "Yes"])
referral = st.selectbox("Heard about ExtraaLearn through Referral?", ["No", "Yes"])

lead_data = {
    "age": age,
    "current_occupation": current_occupation,
    "first_interaction": first_interaction,
    "profile_completed": profile_completed,
    "website_visits": website_visits,
    "time_spent_on_website": time_spent_on_website,
    "page_views_per_visit": page_views_per_visit,
    "last_activity": last_activity,
    "print_media_type1": print_media_type1,
    "print_media_type2": print_media_type2,
    "digital_media": digital_media,
    "educational_channels": educational_channels,
    "referral": referral,
}

if st.button("Predict"):
    response = requests.post(BACKEND_URL + "/v1/lead", json=lead_data)
    if response.status_code == 200:
        result = response.json()
        probability = result["conversion_probability"]
        if result["prediction"] == 1:
            st.success(f"The lead is likely to convert. (Probability: {probability:.2f})")
        else:
            st.warning(f"The lead is unlikely to convert. (Probability: {probability:.2f})")
    else:
        st.error("Error in getting the prediction from the API.")

# batch prediction
st.subheader("Batch Prediction")
uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file is not None:
    if st.button("Predict for Batch"):
        response = requests.post(BACKEND_URL + "/v1/leadbatch", files={"file": uploaded_file})
        if response.status_code == 200:
            st.success("Predictions completed successfully!")
            st.dataframe(pd.DataFrame(response.json()))
        else:
            st.error("Error in getting the predictions from the API.")
