from flask import Flask, render_template

def create_app(config = None):
    app = Flask(__name__)

    @app.route('/')
    def main():
        return render_template("calc_table.html")

    return app
