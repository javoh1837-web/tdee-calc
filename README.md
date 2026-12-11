# TDEE Calculator

A small Flask web app that calculates your Basal Metabolic Rate (BMR) and Total Daily Energy Expenditure (TDEE).

## How it works

- **BMR** is calculated with the [Mifflin-St Jeor equation](https://en.wikipedia.org/wiki/Basal_metabolic_rate#Equations).
- **TDEE** is your BMR multiplied by an activity factor.

| Activity level | Multiplier |
| -------------- | ---------- |
| Sedentary      | 1.2        |
| Light          | 1.375      |
| Moderate       | 1.55       |
| Active         | 1.725      |
| Very active    | 1.9        |

## Inputs

- Gender (male / female)
- Height (cm)
- Weight (kg)
- Age (years)
- Activity level

## Getting started

Requires Python 3.10+.

```bash
git clone https://github.com/javoh1837-web/tdee-calc.git
cd tdee-calc
```

**With pip:**

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

**With Pipenv:**

```bash
pipenv install
pipenv run python app.py
```

Then open <http://localhost:8000>.

## Project structure

```text
tdee-calc/
├── app.py            # Flask app and routes
├── calculator.py     # BMR / TDEE calculation logic
├── templates/        # HTML templates (index, 404, 500)
├── Pipfile
├── Pipfile.lock
└── requirements.txt
```

## Disclaimer

Results are estimates and not medical advice. Consult a healthcare professional for personalized guidance.

## License

Add a license of your choice (e.g. MIT).
