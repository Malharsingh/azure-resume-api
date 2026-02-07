# Azure Resume Backend API

## Description
This is a Flask-based backend API that serves a developer profile/resume.  
Data is stored in **Azure Table Storage** and fetched dynamically.

## Features
- REST API using Flask
- Connects to Azure Table Storage
- Returns profile data in JSON
- Easy to extend for multiple profiles or resumes

## Technologies
- Python 3.x
- Flask
- Azure Table Storage
- Git & GitHub

## How to Run Locally
1. Clone the repo
```bash
git clone https://github.com/<your-username>/azure-resume-api.git
cd azure-resume-api 
```
2. Activate virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```
3. Install dependencies
```bash
pip install -r requirements.txt
```
4. Set Azure connection string
```bash
export AZURE_STORAGE_CONNECTION_STRING="your_connection_string_here"
```
5. Run the API
```bash
python3 app.py
```
6. Test endpoints:
```bash
Home: http://127.0.0.1:5000/
Profile: http://127.0.0.1:5000/api/profile
```
#Deployment
```bash
Ready to deploy to Azure App Service
Uses environment variable for secure credentials


> ⚠️ Important:  
> - Replace `<your-username>` with your GitHub username  
> - Do **not** paste your actual Azure connection string into GitHub  

---

Once you add this to `README.md`, commit and push it:

```bash
git add README.md
git commit -m "Add professional README"
git push origin main
