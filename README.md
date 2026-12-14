# Calculator & Unit Converter

Dark-mode calculator and two-way unit converter built with Python, Flask, and PWA support. Shared math and unit conversion logic lives in `calculator.py` so the web app and terminal CLI stay in sync.

## Architecture

```text
+---------------------------+          +------------------------+
| Browser (calculator.html) |          |Terminal (calculator.py)|
|  UI, Keypad & PWA / SW    |          |  Interactive CLI menu  |
+-------------+-------------+          +-----------+------------+
              |                                      |
   JSON API   | /api/calculate                       | Direct function
   requests   | /api/convert                         | calls
              | /api/history                         |
              v                                      v
+-------------+--------------------------------------+-----------+
|   Flask Server (calculator_app.py)                             |
|   Serves /, /app_manifest.json, /offline-worker.js (BASE_DIR)  |
+-------------+--------------------------------------------------+
              |
              v
+-------------+--------------------------------------------------+
|   Shared Logic (calculator.py)                                 |
|   Math:  add, subtract, multiply, divide                       |
|   Units: km_to_miles, miles_to_km,                             |
|          celsius_to_fahrenheit, fahrenheit_to_celsius          |
+----------------------------------------------------------------+
```


## Request & Offline Flow


Online Mode:
    Input -> calculator.html -> Flask API (/api/*) -> calculator.py
          -> Result + History -> calculator.html

  Offline PWA Mode:
    Launch -> offline-worker.js -> Cache Lookup
          -> (./, ./app_manifest.json, ./Calculator/cal.png) -> calculator.html


## Features


* **Shared Python Core:** `calculator.py` powers both the Flask backend and the interactive terminal menu.
* **Dark-Mode Web UI:** Circular keypad, live equation preview, and self-contained styling with zero external CSS dependencies.
* **Two-Way Unit Converter:** Live conversion between Kilometers <-> Miles and Celsius <-> Fahrenheit.
* **Session History:** Tracks calculations and conversions with tap-to-insert results and one-click clearing.
* **Keyboard & Numpad Support:** Digits, operators, decimals, `%`, `Enter`/`=`, `Backspace`, `Esc`/`Delete`, and numpad keys.
* **Offline & PWA Ready:** Serves `app_manifest.json`, `offline-worker.js`, and `Calculator/cal.png` from `BASE_DIR`.


## Project Structure


```text
Calculator/
├── calculator_app.py     # Flask server, BASE_DIR asset routes, and JSON API endpoints
├── calculator.py         # Shared math/conversion functions and CLI menu
├── calculator.html       # Frontend UI, styles, keyboard handler, and service worker registration
├── app_manifest.json     # PWA manifest ("start_url": "./", icon at Calculator/cal.png)
├── offline-worker.js     # Service worker caching ./, ./app_manifest.json, and ./Calculator/cal.png
├── README.md             # Project documentation
└── Calculator/
    └── cal.png           # PWA icon asset
```

## Quick Start

1. Install Flask:

```bash
py -m pip install flask
# or: python -m pip install flask
```

2. Start the Flask server:

```bash
py calculator_app.py
# or: python calculator_app.py
```

3. Open `http://127.0.0.1:5000/` in your browser. Press `Ctrl + C` in the terminal to stop the server.

Optional terminal mode:

```bash
py calculator.py
# or: python calculator.py
```

## Keyboard Shortcuts


| Keys | Action |
| --- | --- |
| `0`-`9`, `.` | Enter digits and decimal point |
| `+`, `-`, `*`, `/` | Select operator |
| `%` | Convert value to percentage |
| `Enter`, `=` | Evaluate calculation or confirm conversion |
| `Backspace` | Delete last character |
| `Esc`, `Delete` | Clear display (`AC`) or close history drawer |


## API & Routes


* `GET /` — Serves `calculator.html` from `BASE_DIR`.
* `GET /app_manifest.json` — Serves `app_manifest.json` from `BASE_DIR`.
* `GET /offline-worker.js` — Serves `offline-worker.js` from `BASE_DIR`.
* `POST /api/calculate` — Evaluates `{"a", "b", "op"}` via `calculator.py` and updates session history.
* `POST /api/convert` — Converts `{"value", "category", "direction", "save_history"}` and optionally logs to history.
* `GET`, `DELETE /api/history` — Reads or clears session history.


## Next Plans


```text
  Phase 1 (Current)  [##########----------] Core calc, KM/mi & C/F, history, PWA
  Phase 2 (Next)     [#####---------------] Additional unit categories (length, weight, currency)
  Phase 3 (Planned)  [###-----------------] Persistent history storage across reloads
  Phase 4 (Planned)  [##------------------] PWA install status UI & automated tests

```


* Add more unit categories (length, weight, or currency).
* Add persistent history storage across sessions and reloads.
* Surface PWA install/offline status in the UI.
* Add unit and API tests for math operations, conversions, and Flask routes.


## Troubleshooting


* **404 on static or PWA files:** Verify `calculator.html`, `app_manifest.json`, `offline-worker.js`, and `Calculator/cal.png` sit in `BASE_DIR` alongside `calculator_app.py`, restart Flask, and hard-refresh with `Ctrl + Shift + R`.
* **Stale UI or cached service worker:** Press `Ctrl + Shift + R` or unregister the worker in DevTools (`Application` -> `Service Workers`) and reload.
* **Missing Flask:** Install into the interpreter running the script using `python -m pip install flask` or `py -m pip install flask`.