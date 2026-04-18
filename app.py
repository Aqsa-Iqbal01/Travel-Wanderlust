from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

# Process Booking from Modal
@app.route('/process-booking', methods=['POST'])
def process_booking():
    try:
        data = request.form
        name = data.get('name')
        email = data.get('email')
        destination = data.get('destination')
        
        print(f"\n=== NEW BOOKING RECEIVED ===\nName: {name}\nEmail: {email}\nDestination: {destination}\n===========================\n")
        
        return jsonify({
            "status": "success",
            "message": f"Thank you {name}! Your booking for {destination} has been received successfully."
        })
    except:
        return jsonify({"status": "error", "message": "Something went wrong."}), 400

# Contact Form
@app.route('/contact', methods=['POST'])
def contact():
    try:
        data = request.form
        print("\n=== NEW CONTACT MESSAGE ===\n", dict(data))
        return jsonify({
            "status": "success",
            "message": "Thank you! Your message has been received. We'll reply soon."
        })
    except:
        return jsonify({"status": "error", "message": "Failed to send message."}), 400

if __name__ == '__main__':
    app.run(debug=True)