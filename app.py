from flask import Flask, request, render_template
import joblib
import pandas as pd

app = Flask(__name__)
model = joblib.load("C:/Users/ADMIN/Downloads/Demo mô hình/house_price_pipeline.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        try:
            # Thu thập dữ liệu
            longitude = float(request.form["longitude"])
            latitude = float(request.form["latitude"])
            data = {
                "housing_median_age": [float(request.form["housing_median_age"])],
                "total_rooms": [float(request.form["total_rooms"])],
                "total_bedrooms": [float(request.form["total_bedrooms"])],
                "population": [float(request.form["population"])],
                "households": [float(request.form["households"])],
                "median_income": [float(request.form["median_income"])],
                "geo_position": [longitude + latitude],
                "ocean_proximity": [request.form["ocean_proximity"]]
            }

            df_input = pd.DataFrame(data)
            prediction = model.predict(df_input)[0]
            return render_template("index.html", prediction_text=f"{prediction:.2f} USD")

        except Exception as e:
            return render_template("index.html", prediction_text=f"Lỗi: {e}")

    return render_template("index.html", prediction_text=None)

if __name__ == "__main__":
    app.run(debug=True)
