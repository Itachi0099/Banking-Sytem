from flask import Flask, render_template, request, redirect, url_for, session, flash
import os

app = Flask(__name__, template_folder='Templates')
app.secret_key = os.urandom(24)  # Set a secret key for session management

# User data (from the original main.py)
pin_list = [123, 456, 789]
balance_list = [50000, 2000, 500]
name_list = ["name1", "name2", "name3"]

@app.route('/')
def index():
    # If user is already logged in, redirect to dashboard
    if 'user_index' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    try:
        pin_input = int(request.form['pin'])
        
        if pin_input in pin_list:
            # Store user index in session
            user_index = pin_list.index(pin_input)
            session['user_index'] = user_index
            return redirect(url_for('dashboard'))
        else:
            return render_template('index.html', error="Incorrect PIN. Please try again.")
    except ValueError:
        return render_template('index.html', error="Invalid input. Please enter numbers only.")

@app.route('/dashboard')
def dashboard():
    # Check if user is logged in
    if 'user_index' not in session:
        return redirect(url_for('index'))
    
    user_index = session['user_index']
    user_name = name_list[user_index]
    user_balance = balance_list[user_index]
    
    # Get message from session if exists and remove it
    message = None
    if 'message' in session:
        message = session['message']
        session.pop('message', None)
    
    return render_template('dashboard.html', name=user_name, balance=user_balance, message=message)

@app.route('/withdraw', methods=['GET', 'POST'])
def withdraw():
    # Check if user is logged in
    if 'user_index' not in session:
        return redirect(url_for('index'))
    
    user_index = session['user_index']
    user_name = name_list[user_index]
    user_balance = balance_list[user_index]
    
    if request.method == 'POST':
        try:
            amount = int(request.form['amount'])
            
            if amount <= 0:
                return render_template('withdraw.html', name=user_name, balance=user_balance, 
                                      error="Withdrawal amount must be positive.")
            
            if amount > user_balance:
                return render_template('withdraw.html', name=user_name, balance=user_balance, 
                                      error="Not enough balance.")
            
            # Update balance
            balance_list[user_index] -= amount
            
            # Set success message and redirect to dashboard
            session['message'] = f"Successfully withdrew {amount}. Your new balance is {balance_list[user_index]}"
            return redirect(url_for('dashboard'))
            
        except ValueError:
            return render_template('withdraw.html', name=user_name, balance=user_balance, 
                                  error="Invalid input. Please enter a number.")
    
    return render_template('withdraw.html', name=user_name, balance=user_balance)

@app.route('/deposit', methods=['GET', 'POST'])
def deposit():
    # Check if user is logged in
    if 'user_index' not in session:
        return redirect(url_for('index'))
    
    user_index = session['user_index']
    user_name = name_list[user_index]
    user_balance = balance_list[user_index]
    
    if request.method == 'POST':
        try:
            amount = int(request.form['amount'])
            
            if amount <= 0:
                return render_template('deposit.html', name=user_name, balance=user_balance, 
                                      error="Deposit amount must be positive.")
            
            # Update balance
            balance_list[user_index] += amount
            
            # Set success message and redirect to dashboard
            session['message'] = f"Successfully deposited {amount}. Your new balance is {balance_list[user_index]}"
            return redirect(url_for('dashboard'))
            
        except ValueError:
            return render_template('deposit.html', name=user_name, balance=user_balance, 
                                  error="Invalid input. Please enter a number.")
    
    return render_template('deposit.html', name=user_name, balance=user_balance)

@app.route('/logout')
def logout():
    # Clear the session
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)