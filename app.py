import sqlite3
from flask import Flask, render_template, request, redirect, url_for

# Configs
DATABASE = 'hms_database.db'
app = Flask(__name__)

# Funtion abuurista databaseka iyo miisaska
def create_table():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    # Waxaan abuureynaa miiska Dakhliga (Income)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS income (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            customer_name TEXT,
            description TEXT,
            amount REAL NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Wac funtion-ka si uu u abuuro database-ka markii server-ku shaqeeyo
create_table()

# Bogga Hore (Dashboard Aasaasi ah)
@app.route('/')
def index():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    # Soo saar dhamaan dakhliga
    cursor.execute("SELECT * FROM income ORDER BY date DESC")
    incomes = cursor.fetchall()
    conn.close()
    
    # Xisaabinta Total Income
    total_income = sum(item[4] for item in incomes) # item[4] waa amount-ka
    
    return render_template('dashboard.html', incomes=incomes, total_income=total_income)

# Bogga Xaraynta Dakhliga
@app.route('/add_income', methods=['GET', 'POST'])
def add_income():
    if request.method == 'POST':
        # Soo qaad xogta formka
        date = request.form['date']
        customer_name = request.form['customer_name']
        description = request.form['description']
        amount = request.form['amount']
        
        try:
            conn = sqlite3.connect(DATABASE)
            cursor = conn.cursor()
            # Xaraynta xogta cusub
            cursor.execute("INSERT INTO income (date, customer_name, description, amount) VALUES (?, ?, ?, ?)",
                           (date, customer_name, description, amount))
            conn.commit()
            conn.close()
            return redirect(url_for('index')) # Ku celi bogga hore
        except Exception as e:
            # Haddii khalad yimaado
            return f"Error: {e}" 
            
    return render_template('add_income.html')

if __name__ == '__main__':
    # Si aad u shaqeyso: 'pip install flask' iyo 'pip install sqlite3' (ama sqlite3 way ku jirtaa Python)
    app.run(debug=True)
