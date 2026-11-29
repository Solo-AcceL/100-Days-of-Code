from flask import Flask, render_template, request
import requests
import smtplib

url = "https://api.npoint.io/f09509ff9ccd75347bd7"
response = requests.get(url)
data = response.json()
# OWN_EMAIL = YOUR OWN EMAIL ADDRESS
# OWN_PASSWORD = YOUR EMAIL ADDRESS PASSWORD

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html', posts=data)


@app.route('/about')
def about():
    return render_template('about.html')


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        details = request.form
        send_email(details["name"], details["email"], details["phone"], details["message"])
        return render_template("contact.html", msg_sent=True)
    return render_template("contact.html", msg_sent=False)


@app.route('/post/<int:id>')
def show_post(id):
    required_post = None
    for post in data:
        if post['id'] == id:
            required_post = post
    return render_template('post.html', new_post=required_post)


def send_email(name, email, phone, message):
    email_message = f"Subject:New Message\n\nName: {name}\nEmail: {email}\nPhone: {phone}\nMessage:{message}"
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        # connection.login(OWN_EMAIL, OWN_PASSWORD)
        # connection.sendmail(OWN_EMAIL, OWN_EMAIL, email_message)


if __name__ == '__main__':
    app.run(debug=True)
