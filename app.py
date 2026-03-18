from flask import Flask, render_template, jsonify
from analyzer import get_logs_df

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/data')
def data():
    log_data = get_logs_df('data/logfiles.log')
    return jsonify(log_data)

if __name__ == '__main__':    
    app.run(debug=True)