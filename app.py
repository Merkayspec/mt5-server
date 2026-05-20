from flask import Flask, request, jsonify

app = Flask(__name__)

trades = []

@app.route('/trades', methods=['GET'])
def get_trades():
    return jsonify(trades)

@app.route('/trades', methods=['POST'])
def post_trades():
    global trades
    trades = request.get_json()
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run()
