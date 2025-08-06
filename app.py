from flask import Flask, render_template, request
from scraper import fetch_case_data
from database import log_query, init_db

app = Flask(__name__)

with app.app_context():
    init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    case_type = request.form.get('case_type', 'N/A')
    case_number = request.form.get('case_number', 'N/A')
    case_year = request.form.get('case_year', 'N/A')
    result = fetch_case_data(case_type, case_number, case_year)
    log_query(case_type, case_number, case_year, result['status'], raw_html=result['raw_html'])
    return render_template('results.html', data=result['parsed_data'])

if __name__ == '__main__':
    app.run(debug=True)