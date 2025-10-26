from flask import Flask, render_template, request, redirect, url_for, session, flash
from db_config import get_db_connection
from generate_pdf import create_pdf
from send_email import send_confirmation_email
import uuid

app = Flask(__name__)
app.secret_key = 'myappdev123'  # Make sure this is kept secure in production!

# Home Route
@app.route('/')
def home():
    return render_template('home page.html')

# Register Route
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        # Establish database connection
        conn = get_db_connection()
        cursor = conn.cursor()

        # Check if email already exists
        cursor.execute("SELECT * FROM pp WHERE email = %s", (email,))
        existing_user = cursor.fetchone()

        if existing_user:
            flash('Email already registered! Please log in.', 'danger')
            return redirect(url_for('login'))  # Redirect to login if email already exists

        # Insert new user into the database
        cursor.execute("INSERT INTO pp (name, email, password) VALUES (%s, %s, %s)", (name, email, password))
        conn.commit()
        conn.close()

        flash('Registration Successful! Please log in.', 'success')
        return redirect(url_for('login'))  # Redirect to login page after successful registration

    return render_template('register.html')

# Login Route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        # Establish database connection
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        # Query to check if email and password match
        cursor.execute("SELECT * FROM pp WHERE email = %s AND password = %s", (email, password))
        user = cursor.fetchone()

        if user:
            session['user_id'] = user['id']
            session['email'] = user['email']
            flash("Login Successful!", 'success')
            return redirect(url_for('dashboard'))
        else:
            flash("Invalid email or password.", 'danger')

        conn.close()

    return render_template('login.html')

# Dashboard Route (user is logged in)
@app.route('/dashboard')
def dashboard():
    if 'user_id' in session:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM pp WHERE id = %s", (session['user_id'],))
        user = cursor.fetchone()
        conn.close()
        return render_template('dashboard.html', user=user)
    return redirect(url_for('login'))  # If not logged in, redirect to login page

# Application Form Route (requires user login)
@app.route('/application_form')
def application_form():
    if 'user_id' not in session:
        return redirect(url_for('login'))  # Redirect to login if user not logged in
    
    application_id = str(uuid.uuid4())[:8]  # Generate a unique application ID
    return render_template('application_form.html', application_id=application_id)

@app.route('/submit_application', methods=['POST'])
def submit_application():
    if 'user_id' not in session:
        return redirect('/login')  # Redirect to login if user not logged in

    # Get form data
    user_id = session['user_id']
    application_id = request.form['application_id']
    passport_office = request.form['passport_office']
    district = request.form['district']
    full_name = request.form['full_name']
    sex = request.form['sex']
    address = request.form['address']
    dob = request.form['dob']
    mobile = request.form['mobile']
    marital_status = request.form['marital_status']
    spouse_name = request.form.get('spouse_name', '')  # Default to empty if not provided
    father_name = request.form['father_name']
    mother_name = request.form['mother_name']

    # Save to DB
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""INSERT INTO applications 
                      (user_id, application_id, passport_office, district, full_name, sex, address, dob, mobile, marital_status, spouse_name, father_name, mother_name) 
                      VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                   (user_id, application_id, passport_office, district, full_name, sex, address, dob, mobile, marital_status, spouse_name, father_name, mother_name))
    conn.commit()
    conn.close()

    # Generate PDF (Assuming you have a function to create PDF for the application)
    create_pdf(application_id, full_name, passport_office, district, sex, address, dob, mobile, marital_status, spouse_name, father_name, mother_name)

    # Update the status to "Approved" (as per your requirement after submission)
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE applications SET status = 'Approved' WHERE application_id = %s", (application_id,))
    conn.commit()
    conn.close()

    flash('Application Submitted Successfully! Your status is now "Approved".', 'success')

    return redirect(url_for('status'))  # Redirect to status page after successful submission

# Status Route
@app.route('/status')
def status():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Fetch the latest application for the logged-in user
    cursor.execute("SELECT status FROM applications WHERE user_id = %s ORDER BY id DESC LIMIT 1", (user_id,))
    result = cursor.fetchone()

    conn.close()

    if result:
        current_status = result['status']
    else:
        current_status = "No application found"

    return render_template('status.html', status=current_status)


@app.route('/renewal_passport', methods=['POST'])
def renewal_passport():
    user_id = request.form['user_id']
    
    # Update the status in the database
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE pp SET status = 'Renewed' WHERE id = %s", (user_id,))
    conn.commit()
    conn.close()
    
    # Pass a success message back to the renewal form page
    success_message = "Passport renewed successfully!"
    return render_template('renewal.html', success_message=success_message)




# FAQ Route
@app.route('/faq')
def faq():
    return render_template('faq.html')  # Render the FAQ page

# Admin Panel Route
@app.route('/admin')
def admin_panel():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email, status FROM pp")
    users = cursor.fetchall()
    conn.close()
    return render_template('admin.html', users=users)

@app.route('/update_status', methods=['POST'])
def update_status():
    user_id = request.form['user_id']
    new_status = request.form['status']
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE pp SET status = %s WHERE id = %s", (new_status, user_id))
    conn.commit()
    conn.close()
    return redirect('/admin')


# Logout Route
@app.route('/logout')
def logout():
    session.clear()  # Clear session data
    return redirect(url_for('login')) 
 # Redirect to login page after logout
@app.route('/about')
def about():
    return render_template('aboutus.html')

if __name__ == '__main__':
    app.run(debug=True)
