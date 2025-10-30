from flask import Flask, jsonify
import requests

app = Flask(__name__)

# List of backend servers
SERVERS = [
    "http://127.0.0.1:5001",
    "http://127.0.0.1:5002",
    "http://127.0.0.1:5003"
]

current_index = 0

@app.route('/')
def balance_request():
    global current_index

    # Pick the next server (Round Robin)
    target = SERVERS[current_index]
    current_index = (current_index + 1) % len(SERVERS)

    try:
        response = requests.get(target)
        return jsonify({
            "target_server": target,
            "response": response.text
        })
    except Exception as e:
        return jsonify({
            "error": f"Server {target} unreachable",
            "details": str(e)
        }), 502


if __name__ == '__main__':
    app.run(port=8000)
