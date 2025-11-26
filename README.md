# Diabetes Classification App

This is a **Streamlit-based web application** for predicting diabetes based on user input parameters using a pre-trained machine learning model.

![App Screenshot](bg.png)

---

## Features

* Predicts diabetes status based on:

  * Glucose level
  * Blood Pressure
  * Insulin level
  * Body Mass Index (BMI)
  * Diabetes Pedigree Function (DPF)
  * Age
* Displays results in a **beautiful styled result box**.
* Custom **background image** and **footer** for UI enhancement.
* Interactive input using **Streamlit widgets** like sliders and number inputs.

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Ahmed-7-ML/Diabetes_Classification_E2E.git
```

2. Create a virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

**Dependencies:**

* streamlit
* numpy
* scikit-learn
* fastapi
* pydantic
* pickle (built-in with Python)
* base64 (built-in with Python)

---

## Usage

1. Make sure you have the trained model file (`model.pkl`) in the correct path (`../model.pkl` by default).
2. Place your background image in the project folder (e.g., `OIP.webp`).
3. Run the app:

```bash
streamlit run streamlit_app.py
```

4. Open the URL provided by Streamlit (usually `http://localhost:8501`) and interact with the app.

---

## File Structure

```
Diabetes-Classification-App/
│
├─ app.py             # Main Streamlit application
├─ model.pkl          # Pre-trained machine learning model
├─ OIP.webp           # Background image
├─ README.md          # Project documentation
├─ requirements.txt   # Python dependencies
```

---

## Author

**Ahmed Akram Amer** – Built with ❤ by Triple AI

---
