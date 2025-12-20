from flask import Flask, render_template, request, redirect, url_for, session, flash
import re

app = Flask(__name__)
app.secret_key = 'super_secret_key_for_demo_ui_sentinel'

# Demo Credentials
DEMO_USERNAME = 'demo'
DEMO_PASSWORD = 'password123'

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if not username or not password:
            error = "All fields are required"
        elif username == DEMO_USERNAME and password == DEMO_PASSWORD:
            session['user'] = username
            return redirect(url_for('dashboard'))
        else:
            error = "Invalid username or password"
    
    return render_template('login.html', error=error)

@app.route('/dashboard')
def dashboard():
    # Simple fake auth check
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html', username=session['user'])

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    message_type = None
    message_text = None
    
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        if not name or not email or not message:
            message_type = "error"
            message_text = "All fields are required"
        elif not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            message_type = "error"
            message_text = "Please enter a valid email address"
        else:
            message_type = "success"
            message_text = "Thank you for contacting us!"
            
    return render_template('contact.html', message_type=message_type, message_text=message_text)

if __name__ == '__main__':
    app.run(debug=True, port=5000)

