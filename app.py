from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# Database connection setup
def get_db_connection():
    return mysql.connector.connect(
        host='localhost',  # Your MySQL server host
        user='root',  # Your MySQL username
        password='',  # Your MySQL password
        database='feedback_db'  # Your database name
    )

@app.route('/')
def home():
    return render_template('index.html')  # Render the form

@app.route('/submit_feedback', methods=['POST'])
def submit_feedback():
    try:
        # Retrieve form data
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        subject = request.form['subject']
        message = request.form['message']

        # Insert into database (or perform any other action you need)
        connection = get_db_connection()
        cursor = connection.cursor()

        # SQL Insert query
        cursor.execute("""
            INSERT INTO feedback (name, email, phone, subject, message) 
            VALUES (%s, %s, %s, %s, %s)
        """, (name, email, phone, subject, message))
        
        connection.commit()  # Commit the transaction
        cursor.close()
        connection.close()  # Close the connection

        return "Feedback submitted successfully!"
    except Exception as e:
        return f"Error: {str(e)}"  # In case of any error

if __name__ == '__main__':
    app.run(debug=True)  # Run the Flask app
