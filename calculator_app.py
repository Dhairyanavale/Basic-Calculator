import importlib
from pathlib import Path
import calculator as calc

try:
    flask = importlib.import_module("flask")
except ModuleNotFoundError as exc:
    raise RuntimeError(
        "Flask is required. Install it with: python -m pip install flask"
    ) from exc

Flask = flask.Flask
request = flask.request
jsonify = flask.jsonify
send_from_directory = flask.send_from_directory

BASE_DIR = Path(__file__).resolve().parent
app = Flask(__name__, static_folder=str(BASE_DIR), static_url_path="")

@app.route("/app_manifest.json")
def serve_manifest():
    return send_from_directory(str(BASE_DIR), "app_manifest.json")

@app.route("/offline-worker.js")
def serve_worker():
    return send_from_directory(str(BASE_DIR), "offline-worker.js")

@app.route("/")
def serve_index():
    return send_from_directory(str(BASE_DIR), "calculator.html")

history_log = []
def calculate_in_python(a: float, b: float, op: str):
    operations = {
        "+": calc.add,
        "-": calc.subtract,
        "*": calc.multiply,
        "/": calc.divide,
    }
    if op not in operations:
        raise ValueError(f"Unsupported operator: {op}")
    return operations[op](a, b)

def convert_in_python(value: float, category: str, direction: str) -> float:
    if category == "distance":
        return calc.km_to_miles(value) if direction == "A_TO_B" else calc.miles_to_km(value)
    elif category == "temp":
        return calc.celsius_to_fahrenheit(value) if direction == "A_TO_B" else calc.fahrenheit_to_celsius(value)
    raise ValueError("Invalid conversion category")

@app.route("/api/calculate", methods=["POST"])
def api_calculate():
    data = request.get_json(force=True)
    try:
        a = float(data["a"])
        b = float(data["b"])
        op = data["op"]
        result = calculate_in_python(a, b, op)
        clean_result = int(result) if float(result).is_integer() else round(float(result), 8)

        symbol_map = {"+": "+", "-": "−", "*": "×", "/": "÷"}
        equation = f"{a:g} {symbol_map.get(op, op)} {b:g}"
        entry = {"equation": equation, "result": str(clean_result)}
        history_log.insert(0, entry)

        return jsonify({"ok": True, "result": str(clean_result), "equation": equation, "history": history_log})
    except ZeroDivisionError as e:
        return jsonify({"ok": False, "error": str(e)}), 400
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 400

@app.route("/api/convert", methods=["POST"])
def api_convert():
    data = request.get_json(force=True)
    try:
        value = float(data["value"])
        category = data["category"]
        direction = data["direction"]
        converted = convert_in_python(value, category, direction)

        # Save to history_log when '=' / Enter is pressed
        if data.get("save_history"):
            units = ("km", "mi") if category == "distance" else ("°C", "°F")
            from_u, to_u = units if direction == "A_TO_B" else (units[1], units[0])
            equation = f"{value:g} {from_u} → {to_u}"
            history_log.insert(0, {"equation": equation, "result": str(converted)})

        return jsonify({"ok": True, "converted": str(converted), "history": history_log})
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 400

@app.route("/api/history", methods=["GET", "DELETE"])
def api_history():
    global history_log
    if request.method == "DELETE":
        history_log = []
        return jsonify({"ok": True, "history": history_log})
    return jsonify({"ok": True, "history": history_log})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)