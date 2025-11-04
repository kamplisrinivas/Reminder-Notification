# Reminder Notification System

A web-based reminder notification system built using **Flask** and **SQL Server (SSMS)**. This app allows users to set reminders, which are scheduled and triggered via **APScheduler**. Users receive notifications (via email or other methods) when it's time to act on their reminders.

## Features

* **Create Reminders**: Users can input a title, message, and date/time for reminders.
* **Database Integration**: Reminders are stored in **SQL Server** (SSMS) using **SQLAlchemy**.
* **Notification Scheduling**: Reminders are scheduled and sent at the specified time using **APScheduler**.
* **Email Notifications**: Reminders are sent as email notifications (using **Flask-Mail**).

## Technologies Used

* **Python**
* **Flask**: Web framework for building the app.
* **SQL Server**: Database for storing reminders.
* **APScheduler**: Scheduling jobs for reminder notifications.
* **Flask-Mail**: Sending email notifications for reminders.

## Setup & Installation

### Prerequisites

Before you begin, ensure you have the following installed:

* **Python** (version 3.7 or higher)
* **SQL Server** (SSMS) and a database configured.
* An SMTP server (like Gmail, or your own server) for sending email notifications.

### Installing Dependencies

Clone this repository and install the necessary packages:

```bash
git clone https://github.com/your-username/reminder-notification-system.git
cd reminder-notification-system
pip install -r requirements.txt
```

### Configure Database

1. **Set up your SQL Server database** using SQL Server Management Studio (SSMS).
2. Create a table for storing reminders, or you can rely on **SQLAlchemy**'s migration feature to create it automatically.

For **SQLAlchemy**, set your database connection in `config.py`:

```python
# config.py
SQLALCHEMY_DATABASE_URI = 'mssql+pyodbc://username:password@your_server/your_db?driver=ODBC+Driver+17+for+SQL+Server'
```

### Configure Email (Optional)

Edit the **Flask-Mail** settings in `app.py` to configure your email settings:

```python
# app.py
app.config['MAIL_SERVER'] = 'smtp.yourmailserver.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'your_email@example.com'
app.config['MAIL_PASSWORD'] = 'your_email_password'
```

### Running the Application

To start the application, simply run:

```bash
python app.py
```

Visit `http://127.0.0.1:5000` in your browser to access the reminder app.

### Adding Reminders

1. Navigate to the home page (`/`).
2. Fill in the form with your reminder details (title, message, and reminder time).
3. Click **Set Reminder** to save the reminder and schedule it for the notification.

---

## How It Works

* When you add a reminder, the app stores it in the **SQL Server** database.
* **APScheduler** checks all reminders in the database and schedules them to trigger at the specified time.
* At the scheduled time, the app sends a notification via **Flask-Mail** to the user.

---


## Contributing

Feel free to fork the repository and create a pull request if you have any improvements or fixes. For any issues, please create a GitHub issue.

---

## Contact

For questions or support, feel free to reach out via GitHub issues or contact [nivaskampli@gmail.com].

---

### Example Folder Structure

```
reminder-notification-system/
│
├── app.py              # Main Flask app
├── models.py           # SQLAlchemy models for reminders
├── config.py           # Configuration file for database and email settings
├── requirements.txt    # List of Python dependencies
├── templates/
│   ├── index.html      # Reminder form
│   ├── notifications.html  # Reminder notifications
└── static/             # Static files (CSS, JS, images)
```

---

### Notes

* Make sure to handle any issues related to your email service (e.g., Gmail security) when configuring email notifications.
* **APScheduler** can be further customized to handle recurring reminders or other advanced scheduling features.
* You can also extend the app by adding user authentication (using **Flask-Login**) or by implementing push notifications using third-party services like **Twilio**.

