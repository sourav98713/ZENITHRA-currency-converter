from flask import Flask, jsonify, request, render_template
import requests

app = Flask(__name__)


BASE_URL = "https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies"

currencies = ["USD", "INR", "EUR", "GBP", "JPY", "AUD", "CAD", "CNY"]


@app.route("/api/convert", methods=["GET"])
def convert_api():
    from_curr = request.args.get("from")
    to_curr = request.args.get("to")
    amount = float(request.args.get("amount", 1))

    try:
        url = f"{BASE_URL}/{from_curr.lower()}.json"
        response = requests.get(url)

        if response.status_code != 200:
            return jsonify({"error": "API failed"}), 500

        data = response.json()

        
        rate = data[from_curr.lower()][to_curr.lower()]
        result = round(amount * rate, 2)

        return jsonify({
            "from": from_curr,
            "to": to_curr,
            "amount": amount,
            "converted": result
        })

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "API Error"}), 500



@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        amount = float(request.form.get("amount"))
        from_curr = request.form.get("from")
        to_curr = request.form.get("to")

        try:
            url = f"{BASE_URL}/{from_curr.lower()}.json"
            response = requests.get(url)

            if response.status_code != 200:
                return "API Error"

            data = response.json()

            
            rate = data[from_curr.lower()][to_curr.lower()]
            result = round(amount * rate, 2)

            return render_template("result.html",
                                   result=result,
                                   amount=amount,
                                   from_curr=from_curr,
                                   to_curr=to_curr)

        except Exception as e:
            print("Error:", e)
            return "Something went wrong"

    return render_template("index.html", currencies=currencies)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)