from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "your_secret_key"  # Required for session management

# 🏠 Home route redirects to login
@app.route('/')
def home():
    return redirect(url_for('login'))

# 🔐 Login route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        # Simple dummy authentication
        if username == "admin" and password == "admin":
            session['username'] = username
            return redirect(url_for('dashboard'))
    return render_template('login.html', title="Login")

# 🚪 Logout route
@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

# 📊 Dashboard
@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    scans = [
        {"id": 1, "date": "2025-01-15", "score": 92, "high": 2, "medium": 8, "low": 15},
        {"id": 2, "date": "2025-01-10", "score": 88, "high": 4, "medium": 12, "low": 18},
        {"id": 3, "date": "2025-01-05", "score": 85, "high": 5, "medium": 15, "low": 20}
    ]
    return render_template('dashboard.html', title="Dashboard", username=session['username'], scans=scans)

# 🧾 Register
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # Registration logic here (dummy redirect for now)
        return redirect(url_for('login'))
    return render_template('register.html', title="Register")

# ☁️ New Scan
@app.route('/scan', methods=['GET', 'POST'])
def scan():
    if 'username' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        access_key = request.form['access_key']
        secret_key = request.form['secret_key']
        region = request.form['region']
        services = request.form.getlist('services')
        print(access_key, secret_key, region, services)
    return render_template('scan.html', title="New Scan")

# 📜 Reports
@app.route('/report')
def report():
    if 'username' not in session:
        return redirect(url_for('login'))
    reports = [
        {"id": 1, "date": "2025-01-15", "score": 92, "trend": "+4%", "high": 2, "medium": 8, "low": 15, "color": "#00e676"},
        {"id": 2, "date": "2025-01-10", "score": 88, "trend": "+2%", "high": 4, "medium": 12, "low": 18, "color": "#ffb300"},
        {"id": 3, "date": "2025-01-05", "score": 85, "trend": "-1%", "high": 5, "medium": 15, "low": 20, "color": "#ff3b3b"}
    ]
    return render_template('report.html', title="Report", reports=reports)


if __name__ == '__main__':
    app.run(debug=True)
