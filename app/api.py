from flask import Flask, render_template
from app.routes import consults

app = Flask(__name__)
app.register_blueprint(consults.blueprint)

@app.route('/')
def index():
    return render_template('docs.html')
