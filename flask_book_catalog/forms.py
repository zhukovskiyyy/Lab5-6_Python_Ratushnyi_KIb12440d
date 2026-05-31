from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField
from wtforms.validators import DataRequired, Email, Length


class BookForm(FlaskForm):

    title = StringField(
        'Назва книги',
        validators=[
            DataRequired(),
            Length(min=3)
        ]
    )

    email = StringField(
        'Email',
        validators=[
            DataRequired(),
            Email()
        ]
    )

    category = SelectField(
        'Категорія',
        choices=[
            ('fiction', 'Художня'),
            ('study', 'Навчальна'),
            ('other', 'Інше')
        ]
    )

    description = TextAreaField(
        'Опис',
        validators=[
            DataRequired()
        ]
    )