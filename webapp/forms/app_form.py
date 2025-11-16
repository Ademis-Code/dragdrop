from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length


class TaskForm(FlaskForm):
    title = StringField('Nama Tugas', validators=[DataRequired(), Length(min=1, max=50)])
    description = TextAreaField('Deskripsi', validators=[DataRequired(), Length(max=200)])
    submit = SubmitField('Submit')
