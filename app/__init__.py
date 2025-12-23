from flask import Flask
import os

app = Flask(__name__)
app.config.from_object('config')
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

from . import routes