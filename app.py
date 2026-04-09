from flask import Flask, render_template, request
import os
from utils.automl import run_automl

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']

    if file.filename == '':
        return "No file selected"

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    accuracy = run_automl(filepath)

    return render_template('result.html', accuracy=accuracy)

if __name__ == '__main__':
    app.run(debug=True)