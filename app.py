from flask import Flask, render_template, request, redirect
import psycopg2
from dotenv import load_dotenv
import os
import urllib.parse

load_dotenv()

app = Flask(__name__)

DB_USER = "postgres"
DB_PASSWORD = urllib.parse.quote("Merababa@1936")  # Encodes special characters
DB_HOST = "db.hmagpdaxpntnktxwovda.supabase.co"
DB_PORT = "5432"
DB_NAME = "postgres"

def get_db_connection():
    return psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password="Merababa@1936",
        host=DB_HOST,
        port=DB_PORT
    )


@app.route('/', methods=['GET', 'POST'])
def index():
    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == 'POST':
        person = request.form['person']
        date = request.form['date']
        received = float(request.form['received'] or 0)
        sent = float(request.form['sent'] or 0)
        notes = request.form['notes']

        cur.execute('SELECT balance FROM transactions ORDER BY id DESC LIMIT 1')
        print("Hello")
        last_balance = cur.fetchone()
        last_balance = last_balance[0] if last_balance else 0

        print(last_balance)

        new_balance = float(last_balance) + received - sent

        cur.execute('''
            INSERT INTO transactions (person_or_entity, transaction_date, received, sent, balance, notes)
            VALUES (%s, %s, %s, %s, %s, %s)
        ''', (person, date, received, sent, new_balance, notes))

        conn.commit()
        cur.close()
        conn.close()
        return redirect('/view')

    return render_template('index.html')

@app.route('/view')
def view():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM transactions ORDER BY id')
    transactions = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('view.html', transactions=transactions)

if __name__ == '__main__':
    app.run(debug=True)
