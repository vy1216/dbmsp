from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SelectField, FloatField, SubmitField
from wtforms.validators import DataRequired, Optional

class EditProfileForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired()])
    age = IntegerField('Age', validators=[Optional()])
    gender = SelectField('Gender', choices=[('male', 'Male'), ('female', 'Female'), ('other', 'Other')], validators=[Optional()])
    contact = StringField('Contact', validators=[Optional()])
    weight = FloatField('Weight', validators=[Optional()])
    height = FloatField('Height', validators=[Optional()])
    submit = SubmitField('Save Changes')
