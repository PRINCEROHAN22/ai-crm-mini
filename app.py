from flask import Flask, render_template, request, redirect
import csv
import os

app = Flask(__name__)

LEADS_FILE = 'leads.csv'

# Load leads from CSV
def load_leads():
    leads = []
    if os.path.exists(LEADS_FILE):
        with open(LEADS_FILE, newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                leads.append(row)
    return leads

# Save leads to CSV
def save_leads(leads):
    with open(LEADS_FILE, 'w', newline='') as f:
        fieldnames = ['Name', 'Email', 'Company', 'Status']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for lead in leads:
            writer.writerow(lead)

@app.route('/', methods=['GET', 'POST'])
def index():
    leads = load_leads()
    if request.method == 'POST':
        file = request.files['file']
        if file and file.filename.endswith('.csv'):
            file.save(LEADS_FILE)
            leads = load_leads()
    return render_template('crm.html', leads=leads)

@app.route('/update', methods=['POST'])
def update():
    leads = load_leads()
    index = int(request.form['index'])
    new_status = request.form['status']
    leads[index]['Status'] = new_status
    save_leads(leads)
    return redirect('/')

@app.route('/generate', methods=['POST'])
def generate():
    name = request.form['name']
    company = request.form['company']
    message = f"Hi {name}, I noticed your amazing work at {company}! I help companies like yours grow using automation tools. Would love to connect!"
    return message

if __name__ == '__main__':
    app.run(debug=True)
