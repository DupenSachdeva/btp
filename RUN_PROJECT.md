# How to Run This Project

## 1. Open the Project Folder

In PowerShell, go to the project directory:

```powershell
cd "C:\dupen\btp\Interpretable Prediction of a Decentralized Smart Grid Based on Machine Learning and Explainable Artificial Intelligence"
```

## 2. Create or Activate the Virtual Environment

If `.venv` already exists, activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

If `.venv` does not exist, create it first:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## 3. Install Requirements

```powershell
pip install -r requirements.txt
```

## 4. Make Sure the Model Exists

The app loads this file on startup:

```text
model/model_sc.sav
```

If the model file is missing, run:

```powershell
python train_model.py
```

## 5. Run the Flask App

```powershell
python app.py
```

By default, the app runs at:

```text
http://127.0.0.1:5000
```

Open this URL in your browser.

## 6. If Port 5000 Is Busy

Run the app on another port, for example `5002`:

```powershell
python -c "from app import app; app.run(host='127.0.0.1', port=5002)"
```

Then open:

```text
http://127.0.0.1:5002
```

## Useful Pages

```text
http://127.0.0.1:5000/
http://127.0.0.1:5000/home
http://127.0.0.1:5000/prediction
http://127.0.0.1:5000/about
```
