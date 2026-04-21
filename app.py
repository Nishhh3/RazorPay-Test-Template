from flask import Flask, jsonify, request, render_template
import razorpay
app = Flask(__name__)

#  YOUR TEST KEYS
client = razorpay.Client(auth=("key_id", "secret_key"))

@app.route("/")
def home():
    return render_template("index.html")   

@app.route("/create_order")
def create_order():
    order = client.order.create({
        "amount": 50000,
        "currency": "INR",
        "payment_capture": 1
    })
    return jsonify(order)

@app.route("/payment_success", methods=["POST"])
def payment_success():
    print(request.json)
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(debug=True)
