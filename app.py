from flask import Flask, request, render_template, redirect, url_for, session, send_file
import joblib
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Required for session management

# Load your Random Forest model (without biological metrics)
model = joblib.load('random_forest_model_no_bio.pkl')

# Mapping numerical predictions to descriptive labels
prediction_mapping = {
    0: 'low/normal',
    1: 'medium',
    2: 'high'
}

@app.route('/')
def home():
    return render_template('stress_predict.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        emp_name = request.form['emp_name']
        emp_id = request.form['emp_id']
        Age = float(request.form['Age'])
        Hours_worked = float(request.form['Hours_worked'])
        sleeping_hours = float(request.form['sleeping_hours'])
        meetings_per_day = float(request.form['meetings_per_day'])
        Credit_received = float(request.form['Credit_received'])

        # Prepare the input data for the model (without blood pressure and body temperature)
        # Feature order: ['Age', 'Hours Worked', 'Sleeping Hours', 'Meetings per Day', 'Credit Received']
        data = [[Age, Hours_worked, sleeping_hours, meetings_per_day, Credit_received]]
        
        # Make prediction using the Random Forest model
        numerical_prediction = model.predict(data)[0]
        descriptive_prediction = prediction_mapping[numerical_prediction]

        # Store results in session for the results page
        session['prediction'] = descriptive_prediction
        session['emp_name'] = emp_name
        session['emp_id'] = emp_id
        session['form_data'] = {
            'Age': Age,
            'Hours_worked': Hours_worked,
            'sleeping_hours': sleeping_hours,
            'meetings_per_day': meetings_per_day,
            'Credit_received': Credit_received
        }

        # Redirect to results page
        return redirect(url_for('results'))

@app.route('/results')
def results():
    # Get results from session
    prediction = session.get('prediction')
    emp_name = session.get('emp_name')
    emp_id = session.get('emp_id')
    form_data = session.get('form_data')
    
    if not prediction:
        # If no prediction in session, redirect to home
        return redirect(url_for('home'))
    
    return render_template('results.html', 
                         prediction=prediction, 
                         emp_name=emp_name, 
                         emp_id=emp_id, 
                         form_data=form_data)

@app.route('/medical-professionals')
def medical_professionals():
    return render_template('medical_professionals.html')

@app.route('/download-wellness-guide/<stress_level>')
def download_wellness_guide(stress_level):
    """Download the appropriate PDF based on stress level"""
    
    # Map stress levels to PDF filenames
    pdf_mapping = {
        'low/normal': 'Low_Stress_Wellness_Guidelines.pdf',
        'low': 'Low_Stress_Wellness_Guidelines.pdf',
        'normal': 'Low_Stress_Wellness_Guidelines.pdf',
        'medium': 'Medium_Stress_Wellness_Guidelines.pdf',
        'high': 'High_Stress_Wellness_Guidelines.pdf'
    }
    
    # Get the appropriate PDF filename
    pdf_filename = pdf_mapping.get(stress_level.lower(), 'Low_Stress_Wellness_Guidelines.pdf')
    
    # Full path to the PDF file
    pdf_path = os.path.join('static', pdf_filename)
    
    # Check if file exists
    if not os.path.exists(pdf_path):
        return f"PDF file not found for stress level: {stress_level}", 404
    
    # Send the file for download
    return send_file(
        pdf_path,
        as_attachment=True,
        download_name=f"Wellness_Guide_{stress_level.replace('/', '_').title()}.pdf",
        mimetype='application/pdf'
    )

if __name__ == '__main__':
    app.run(debug=True)
