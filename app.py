from flask import Flask, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Custom metric
REQUEST_COUNT = Counter(
    'app_requests_total',
    'Total HTTP requests'
)

@app.route("/")
def home():
    REQUEST_COUNT.inc()
    return "Hello from AM-DIP"

@app.route("/health")
def health():
    return "OK"

# IMPORTANT: Prometheus endpoint
@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

app.run(host="0.0.0.0", port=5000)
