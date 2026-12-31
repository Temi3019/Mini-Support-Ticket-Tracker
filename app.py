
from flask import Flask, render_template

app = Flask(__name__)

# Sample support ticket data
tickets = [
    {
        "id": "TKT001",
        "customer": "John",
        "issue": "Cannot access email",
        "status": "Open"
    },
    {
        "id": "TKT002",
        "customer": "Mary",
        "issue": "Password reset request",
        "status": "Resolved"
    },
    {
        "id": "TKT003",
        "customer": "David",
        "issue": "VPN connectivity issue",
        "status": "Pending"
    }
]


# Homepage route
@app.route("/")
def home():
    return render_template("index.html", tickets=tickets)


# Health check route
@app.route("/health")
def health():
    return "Application is healthy!"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
