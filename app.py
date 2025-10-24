from flask import Flask, render_template, jsonify
import random
import time

app = Flask(__name__)

# Variable to keep track of the alternating state
alternate_state = True

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/data')
def sensor_data():
    global alternate_state
    
    # Simulate alternating states
    if alternate_state:
        # Simulate "Good" state: Temperature between 20 and 30, pH between 6.5 and 7.5
        temperature = random.randint(20, 30)
        ph_level = round(random.uniform(6.5, 7.5), 2)
        spoilage_status = "Good"
    else:
        # Simulate "Spoiled" state: Temperature above 35, pH out of range
        temperature = random.randint(36, 45)
        ph_level = round(random.uniform(4.5, 6.0), 2)
        spoilage_status = "Spoiled"
    
    # Toggle the state for the next refresh
    alternate_state = not alternate_state
    
    return jsonify({
        "temperature": temperature,
        "phLevel": ph_level,
        "spoilageStatus": spoilage_status
    })

if __name__ == "__main__":
    app.run(debug=True)
