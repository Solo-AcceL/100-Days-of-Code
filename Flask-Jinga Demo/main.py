from flask import Flask, render_template
import random
import datetime as dt
import requests

app = Flask(__name__)


@app.route("/")
def home():
    random_num = random.randint(1, 100)
    current_year = dt.datetime.now().year
    return render_template("index.html", num=random_num, year=current_year)


@app.route("/guess/<name>")
def guess(name):
    response1 = requests.get(f"https://api.agify.io?name={name}")
    response2 = requests.get(f"https://api.genderize.io?name={name}")
    name_age = response1.json()["age"]
    name_gender = response2.json()["gender"]
    return render_template("age-gender.html", age=name_age, gender=name_gender, name=name)


if __name__ == "__main__":
    app.run(debug=True)
