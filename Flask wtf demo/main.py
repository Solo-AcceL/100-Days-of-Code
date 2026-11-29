from flask import Flask, render_template
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length
from flask_bootstrap import Bootstrap


class LoginForm(FlaskForm):
    email = StringField(label='Email', validators=[DataRequired(), Email(check_deliverability=True, allow_empty_local=True)])
    password = PasswordField(label='Password', validators=[DataRequired(), Length(min=8, max=16, message="Password must be atleast 8 characters long")])
    submit = SubmitField(label='Log In')


app = Flask(__name__)
Bootstrap(app)

app.secret_key = "flaskflaskflask"


@app.route("/")
def home():
    return render_template('index.html')


@app.route("/login", methods=["GET", "POST"])
def login():
    my_form = LoginForm()
    if my_form.validate_on_submit():
        if my_form.email.data == "admin@email.com" and my_form.password.data == "12345678":
            return render_template('success.html')
        return render_template('denied.html')
    return render_template('login.html', form=my_form)


if __name__ == '__main__':
    app.run(debug=True)