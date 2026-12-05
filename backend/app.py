import joblib
import pandas as pd
from flask import Flask, request, jsonify

# initializing the Flask app
lead_predictor_api = Flask("ExtraaLearn Lead Conversion Predictor")

# loading the trained model
model = joblib.load("lead_conversion_model_v1_0.joblib")

# columns in the same order as used in training
features = ["age", "website_visits", "time_spent_on_website", "page_views_per_visit",
            "current_occupation", "first_interaction", "profile_completed", "last_activity",
            "print_media_type1", "print_media_type2", "digital_media", "educational_channels", "referral"]


# home page
@lead_predictor_api.get("/")
def home():
    return "Welcome to the ExtraaLearn Lead Conversion Prediction API"


# endpoint to predict for one lead
@lead_predictor_api.post("/v1/lead")
def predict_lead():
    lead_data = request.get_json()

    # converting the input to a dataframe
    input_data = pd.DataFrame([lead_data])[features]

    prediction = model.predict(input_data).tolist()[0]
    probability = model.predict_proba(input_data)[0][1]

    return jsonify({"prediction": prediction, "conversion_probability": round(float(probability), 4)})


# endpoint to predict for a batch of leads (CSV file)
@lead_predictor_api.post("/v1/leadbatch")
def predict_lead_batch():
    file = request.files["file"]
    input_data = pd.read_csv(file)

    # if there is no ID column, using row numbers as ID
    if "ID" not in input_data.columns:
        input_data["ID"] = range(1, len(input_data) + 1)

    input_data["prediction"] = model.predict(input_data[features])
    input_data["conversion_probability"] = model.predict_proba(input_data[features])[:, 1].round(4)

    output = input_data[["ID", "prediction", "conversion_probability"]]
    return jsonify(output.to_dict(orient="records"))


if __name__ == "__main__":
    lead_predictor_api.run(debug=True)
