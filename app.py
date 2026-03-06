"""
Fruit Slot — веб-сервер гри.
Запуск: python app.py
Відкрити в браузері: http://127.0.0.1:5000
"""
import os
from flask import Flask, send_from_directory, request, jsonify
from flask_cors import CORS
from game_engine import run_spin

app = Flask(__name__, static_folder="static")
CORS(app)  # щоб фронт на Vercel міг викликати API на Render


@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.route("/<path:path>")
def static_files(path):
    return send_from_directory("static", path)


@app.route("/api/spin", methods=["POST"])
def api_spin():
    try:
        data = request.get_json() or {}
        bet = int(data.get("betPerLine", 1))
        if bet < 1:
            bet = 1
        if bet > 100:
            bet = 100
    except Exception:
        bet = 1

    grid, total_win, details = run_spin(bet_per_line=bet)
    # grid[row][col] = symbol_id (1-9)
    wins = [{"line": line_idx, "amount": amount, "desc": desc} for line_idx, amount, desc in details]
    return jsonify({
        "grid": grid,
        "totalWin": total_win,
        "wins": wins,
    })


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    app.run(host="127.0.0.1", port=5000, debug=True)
