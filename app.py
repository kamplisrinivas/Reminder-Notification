from flask import Flask, render_template, redirect, url_for, flash, request
from config import Config
from flask_sqlalchemy import SQLAlchemy
from forms import ComplianceForm
from datetime import datetime
import smtplib

# --------- Initialize Flask App ---------
app = Flask(__name__)
app.config.from_object(Config)  # Config must include SQLALCHEMY_DATABASE_URI, SECRET_KEY, etc.

# --------- Initialize DB ---------
db = SQLAlchemy(app)  # Initialize DB first



# --------- Import Models AFTER db is initialized ---------
from models import Compliance

db.init_app(app)

# ---------- EMAIL FUNCTION ----------
def send_email(subject, message, to_emails):
    sender = "youremail@gmail.com"
    password = "your-app-password"  # Gmail app password

    body = f"Subject: {subject}\n\n{message}"
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(sender, password)
    server.sendmail(sender, to_emails.split(','), body)
    server.quit()

# ---------- ROUTES ----------
@app.route('/')
def index():
    compliances = Compliance.query.order_by(Compliance.due_date).all()
    return render_template('index.html', compliances=compliances)

@app.route('/add', methods=['GET', 'POST'])
def add_compliance():
    form = ComplianceForm()
    if form.validate_on_submit():
        new = Compliance(
            act_name=form.act_name.data,
            return_type=form.return_type.data,
            form_name=form.form_name.data,
            due_date=form.due_date.data,
            department=form.department.data,
            reminder_days=form.reminder_days.data,
            email_recipients=form.email_recipients.data
        )
        db.session.add(new)
        db.session.commit()
        flash('Compliance added successfully!', 'success')
        return redirect(url_for('index'))
    return render_template('add_compliance.html', form=form)

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_compliance(id):
    compliance = Compliance.query.get_or_404(id)
    form = ComplianceForm(obj=compliance)
    if form.validate_on_submit():
        form.populate_obj(compliance)
        db.session.commit()
        flash('Compliance updated successfully!', 'success')
        return redirect(url_for('index'))
    return render_template('edit_compliance.html', form=form, compliance=compliance)

@app.route('/delete/<int:id>', methods=['GET'])
def delete_compliance(id):
    compliance = Compliance.query.get_or_404(id)
    db.session.delete(compliance)
    db.session.commit()
    flash('Compliance deleted.', 'danger')
    return redirect(url_for('index'))

# ---------- EMAIL REMINDER COMMAND ----------
@app.cli.command("send-reminders")
def send_reminders():
    today = datetime.today().date()
    compliances = Compliance.query.all()
    for c in compliances:
        days_until_due = (c.due_date - today).days
        if days_until_due == c.reminder_days:
            subject = f"Reminder: {c.act_name} due on {c.due_date}"
            message = (
                f"Please file {c.form_name} for {c.act_name} by {c.due_date}.\n"
                f"Department: {c.department}"
            )
            send_email(subject, message, c.email_recipients)
            print(f"Reminder sent for {c.act_name}")

# ---------- CREATE TABLES & RUN APP ----------
if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # creates the database if it doesn't exist
    app.run(debug=True, host='0.0.0.0', port=5000)
