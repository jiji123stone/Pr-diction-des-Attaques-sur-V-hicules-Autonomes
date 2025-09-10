from flask import Flask, request, jsonify
import pickle
import pandas as pd
from flask_cors import CORS

# Initialize Flask app and enable CORS
app = Flask(__name__)
CORS(app)

# Load models and scalers
with open("RobustScaler.pkl", "rb") as f:
    scaler = pickle.load(f)

with open("TreeDecModel_1.pkl", "rb") as f:
    model_decTree = pickle.load(f)

with open("MinMaxScaler.pkl", "rb") as f:
    scalerMinMax = pickle.load(f)

with open("Model_Logistic.pkl", "rb") as f:
    model_Logistic = pickle.load(f)


# GPS Spoofing Prediction
# GPS Spoofing Prediction
def predict_data_GPS(new_data):
    # Append a default feature to ensure 8 features for MinMaxScaler
    while len(new_data) < scalerMinMax.n_features_in_:
        new_data.append(0)  # Add a default value of 0

    # Log the input for debugging
    print(f"Adjusted input data: {new_data}")
    print(f"Expected number of features for MinMaxScaler: {scalerMinMax.n_features_in_}")

    # Normalize input
    new_data_scaled = scalerMinMax.transform([new_data])
    print(f"Scaled data (8 features): {new_data_scaled}")

    # Use only the first 7 features for prediction
    adjusted_data = new_data_scaled[:, :7]
    print(f"Adjusted data for LogisticRegression (7 features): {adjusted_data}")

    # Make prediction
    prediction = model_Logistic.predict(adjusted_data)
    predicted_label = (prediction > 0.5).astype("int32")
    print(f"Prediction: {predicted_label}")

    return predicted_label[0]


# Vehicle Data Prediction
def PredictTreeDec(X):
    df0 = pd.DataFrame([X], columns=[
        'DATA[0]', 'DATA[1]', 'DATA[2]', 'DATA[3]',
        'DATA[4]', 'DATA[5]', 'DATA[6]', 'DATA[7]'
    ])
    X_scaled = scaler.transform(df0)
    y = model_decTree.predict(X_scaled)
    return y[0]


@app.route('/predictGPS', methods=['POST'])
def gps_predict():
    try:
        # Parse input data
        data = request.form
        yaw_rate = float(data['yaw'])
        velocity = float(data['velocity'])
        steer = float(data['distance_to_home'])
        amsl = float(data['heading'])
        gps_lat = float(data['gps_latitude'])
        gps_lon = float(data['gps_longitude'])
        d_home = float(data['xtrack_error'])

        # Prepare input list
        input_features = [yaw_rate, velocity, steer, amsl, gps_lat, gps_lon, d_home]
        
        # Make prediction
        prediction = predict_data_GPS(input_features)
        return jsonify({"predictionGps": int(prediction)})

    except Exception as e:
        # Return error with detailed message
        print(f"Error: {e}")
        return jsonify({"error": str(e)}), 400


@app.route('/predict', methods=['POST'])
def vehicle_predict():
    try:
        data = request.form
        values = [
            int(data['rpm_mot']), int(data['vitesse']),
            int(data['post_acc']), int(data['temp_moteur']),
            int(data['diesl']), int(data['angle_dir']),
            int(data['frein']), int(data['post_vitesse'])
        ]

        prediction = PredictTreeDec(values)
        return jsonify({"prediction": int(prediction)})

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": str(e)}), 400


if __name__ == '__main__':
    app.run(debug=True)
