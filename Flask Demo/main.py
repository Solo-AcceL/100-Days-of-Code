from flask import Flask

app = Flask(__name__)


def make_bold(function):
    def wrapper_function():
        x = function()
        return f"<b>{x}</b>"
    return wrapper_function


def make_emphasis(function):
    def wrapper_function():
        x = function()
        return f"<em>{x}</em>"
    return wrapper_function


def make_underline(function):
    def wrapper_function():
        x = function()
        return f"<u>{x}</u>"
    return wrapper_function


@app.route('/')
def hello_world():
    return "Hello World"


@app.route('/bye')
@make_bold
@make_emphasis
@make_underline
def bye():
    return "BYE!!!"


@app.route('/<name>')
def greet(name):
    return f"Hello {name}"


if __name__ == '__main__':
    app.run(debug=True)
