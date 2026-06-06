from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

DEFAULT_CHIP_VALUES = {
    "white": 0.25, "red": 0.5, "green": 1, "blue": 2, "black": 4,
    "purple": 8, "brown": 16, "grey": 32, "pink": 64, "yellow": 128,
    "orange": 256, "burgundy": 512, "light-blue": 1024
}
DEFAULT_SELECTED_CHIPS = ["white", "red", "green", "blue", "black"]

@app.route('/', methods=['GET'])
def index():
    # Defaults will be overridden by localStorage on the frontend
    return render_template('index.html',
                          chip_values=DEFAULT_CHIP_VALUES,
                          selected_chips=DEFAULT_SELECTED_CHIPS)

@app.route('/chip-setup', methods=['GET'])
def chip_setup():
    # Defaults will be overridden by localStorage on the frontend
    return render_template('chip_setup.html',
                          chip_values=DEFAULT_CHIP_VALUES,
                          selected_chips=DEFAULT_SELECTED_CHIPS,
                          all_chips=list(DEFAULT_CHIP_VALUES.keys()))

@app.route('/save-chip-values', methods=['POST'])
def save_chip_values():
    # Frontend handles persistence via localStorage
    return jsonify({"success": True})

@app.after_request
def add_security_headers(response):
    # Implement CSP as per requirements
    response.headers['Content-Security-Policy'] = (
        "default-src 'self'; "
        "script-src 'self' https://cdn.jsdelivr.net 'unsafe-inline'; "
        "style-src 'self' https://cdn.jsdelivr.net 'unsafe-inline'; "
        "img-src 'self' data:;"
    )
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'

    # Explicitly set Cache-Control for static assets (Flask 2.3+ compatibility)
    if request.path.startswith('/static/'):
        response.headers['Cache-Control'] = 'public, max-age=31536000'

    return response

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json(silent=True)
        if data is None:
            return jsonify({"error": "Invalid request: Malformed JSON"}), 400

        friends = data.get('friends', [])
        if not isinstance(friends, list):
            return jsonify({"error": "Invalid request: 'friends' must be a list"}), 400

        # Enforce maximum player limit to mitigate DoS
        if len(friends) > 100:
            return jsonify({"error": "Invalid request: Too many players (max 100)"}), 400

        # Validate friends format
        for entry in friends:
            if not isinstance(entry, list) or len(entry) != 2 or not isinstance(entry[0], str):
                return jsonify({"error": "Invalid request: Each friend entry must be [name, value]"}), 400

        # Get chip values from request (sent from frontend localStorage)
        chip_values = data.get('chip_values', DEFAULT_CHIP_VALUES)
        if not isinstance(chip_values, dict):
            return jsonify({"error": "Invalid request: 'chip_values' must be a dictionary"}), 400

        selected_chips = data.get('selected_chips', DEFAULT_SELECTED_CHIPS)
        if not isinstance(selected_chips, list):
            return jsonify({"error": "Invalid request: 'selected_chips' must be a list"}), 400

        buy_ins = data.get('buy_ins', {})
        if not isinstance(buy_ins, dict):
            return jsonify({"error": "Invalid request: 'buy_ins' must be a dictionary"}), 400

        chip_counts_all = data.get('chip_counts', {})
        if not isinstance(chip_counts_all, dict):
            return jsonify({"error": "Invalid request: 'chip_counts' must be a dictionary"}), 400

        # Calculation logic
        original_balances = {}
        chip_totals = {}
        buy_ins_dict = {}

        for i, friend in enumerate(friends):
            name = friend[0]

            # Strict numeric validation for buy_in
            raw_buy_in = buy_ins.get(name, 0)
            buy_in = raw_buy_in if isinstance(raw_buy_in, (int, float)) else 0

            # Defensive type check for chip_counts
            player_chip_counts = chip_counts_all.get(name, {})
            if not isinstance(player_chip_counts, dict):
                player_chip_counts = {}

            chip_total = 0
            for color in selected_chips:
                if color in chip_values:
                    # Strict numeric validation for chip counts and values
                    count = player_chip_counts.get(color, 0)
                    count = count if isinstance(count, (int, float)) else 0
                    val = chip_values.get(color, 0)
                    val = val if isinstance(val, (int, float)) else 0
                    chip_total += count * val

            actual_balance = chip_total - buy_in
            original_balances[name] = actual_balance
            chip_totals[name] = chip_total
            buy_ins_dict[name] = buy_in
            friends[i] = (name, actual_balance)

        total_imbalance = sum(amt for _, amt in friends)

        # Calculate adjusted balances (after balancing)
        adjusted_balances = {}
        if abs(total_imbalance) > 0.01:
            adj = -total_imbalance / len(friends)
            for name, balance in friends:
                adjusted_balances[name] = balance + adj
        else:
            for name, balance in friends:
                adjusted_balances[name] = balance

        # Generate transactions
        creditors = [(n, b) for n, b in adjusted_balances.items() if b > 0]
        debtors = [(n, -b) for n, b in adjusted_balances.items() if b < 0]
        transactions = []
        i, j = 0, 0
        while i < len(debtors) and j < len(creditors):
            amt = min(debtors[i][1], creditors[j][1])
            if amt > 0.01:
                transactions.append({
                    "payer": debtors[i][0],
                    "receiver": creditors[j][0],
                    "amount": round(amt, 2)
                })
            debtors[i] = (debtors[i][0], debtors[i][1] - amt)
            creditors[j] = (creditors[j][0], creditors[j][1] - amt)
            if debtors[i][1] < 0.01: i += 1
            if creditors[j][1] < 0.01: j += 1

        # Create detailed player summary
        players_summary = []
        for name, _ in friends:
            players_summary.append({
                "name": name,
                "buy_in": buy_ins_dict.get(name, 0),
                "chip_total": chip_totals.get(name, 0),
                "profit_loss_original": original_balances.get(name, 0),
                "profit_loss_balanced": adjusted_balances.get(name, 0)
            })

        return jsonify({
            "transactions": transactions,
            "players_summary": players_summary,
            "total_imbalance": round(total_imbalance, 2),
            "has_imbalance": abs(total_imbalance) > 0.01
        })
    except Exception:
        # Generic error message to avoid information leakage
        return jsonify({"error": "An error occurred during calculation"}), 400

if __name__ == "__main__":
    # Disable debug mode for production security
    app.run(debug=False)