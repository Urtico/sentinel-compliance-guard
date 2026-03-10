from flask import Flask, render_template_string, request, redirect
import sqlite3
from main import SentinelApp
from report_generator import ReportGenerator

app = Flask(__name__)
sentinel = SentinelApp()
reporter = ReportGenerator()

# Modern Dark Mode Arayüzü
UI_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Sentinel Compliance Guard</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { background-color: #0f172a; color: #e2e8f0; font-family: 'Segoe UI', sans-serif; }
        .card { background-color: #1e293b; border: 1px solid #334155; border-radius: 12px; }
        .table { color: #e2e8f0; }
        .btn-sentinel { background-color: #3b82f6; color: white; border-radius: 8px; font-weight: bold; }
        .status-flagged { color: #f87171; font-weight: bold; }
        .status-approved { color: #4ade80; font-weight: bold; }
    </style>
</head>
<body class="p-5">
    <div class="container">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <h1>🛡️ Sentinel Compliance Guard</h1>
            <form action="/report" method="post">
                <button type="submit" class="btn btn-outline-info">📥 Generate Audit Report</button>
            </form>
        </div>
        
        <div class="row g-4">
            <div class="col-md-4">
                <div class="card p-4 shadow">
                    <h4 class="mb-3">New Compliance Scan</h4>
                    <form action="/check" method="post">
                        <div class="mb-3">
                            <label class="form-label">User ID</label>
                            <input type="text" name="uid" class="form-control bg-dark text-white border-secondary" placeholder="e.g. Urtico_02" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Age</label>
                            <input type="number" name="age" class="form-control bg-dark text-white border-secondary" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Annual Income ($)</label>
                            <input type="number" name="income" class="form-control bg-dark text-white border-secondary" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Transaction Amount ($)</label>
                            <input type="number" name="tx_amount" class="form-control bg-dark text-white border-secondary" placeholder="Check for AML" required>
                        </div>
                        <button type="submit" class="btn btn-sentinel w-100">🚀 Run Sentinel Scan</button>
                    </form>
                </div>
            </div>

            <div class="col-md-8">
                <div class="card p-4 shadow">
                    <h4 class="mb-3">Live Audit Trail</h4>
                    <div class="table-responsive">
                        <table class="table table-hover">
                            <thead>
                                <tr>
                                    <th>Timestamp</th>
                                    <th>User</th>
                                    <th>Result</th>
                                    <th>Details</th>
                                </tr>
                            </thead>
                            <tbody>
                                {% for row in logs %}
                                <tr>
                                    <td><small>{{ row[1] }}</small></td>
                                    <td>{{ row[2] }}</td>
                                    <td class="status-{{ 'flagged' if 'REJECT' in row[4] else 'approved' }}">{{ row[4] }}</td>
                                    <td><small>{{ row[5][:40] }}...</small></td>
                                </tr>
                                {% endfor %}
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    conn = sqlite3.connect('compliance_guard.db')
    logs = conn.execute("SELECT * FROM audit_trail ORDER BY id DESC LIMIT 10").fetchall()
    conn.close()
    return render_template_string(UI_HTML, logs=logs)

@app.route('/check', methods=['POST'])
def check():
    uid = request.form['uid']
    age = int(request.form['age'])
    income = int(request.form['income'])
    tx_amount = int(request.form['tx_amount'])
    
    user_data = {'age': age, 'annual_income': income, 'data_sharing_approved': True}
    transactions = [{'amount': tx_amount}]
    
    sentinel.run_check(uid, user_data, transactions)
    return redirect('/')

@app.route('/report', methods=['POST'])
def report():
    reporter.generate_summary()
    return redirect('/')

if __name__ == "__main__":
    app.run(port=5005, debug=True)