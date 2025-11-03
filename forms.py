from flask_wtf import FlaskForm
from wtforms import StringField, DateField, IntegerField, SubmitField
from wtforms.validators import DataRequired

class ComplianceForm(FlaskForm):
    act_name = StringField('Act Name', validators=[DataRequired()])
    return_type = StringField('Return / Filing')
    form_name = StringField('Form')
    due_date = DateField('Due Date', validators=[DataRequired()])
    department = StringField('Department')
    reminder_days = IntegerField('Reminder Days Before Due Date', default=3)
    email_recipients = StringField('Email Recipients (comma-separated)')
    submit = SubmitField('Save')
