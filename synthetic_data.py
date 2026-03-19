import random
import uuid
import math
import numpy as np 

class SyntheticFinanceData:

    def __init__(self, num_rows):
        self.num_rows = num_rows

    def generate_age(self):
        # Distribución normal centrada en 40 años
        age = int(random.gauss(40, 15))
        return max(18, min(85, age))

    def generate_income(self):
        # 3% son perfiles de altos ingresos (Outliers realistas)
        if random.random() < 0.03:
            return round(math.exp(random.gauss(12.5, 0.4)), 2)
        # El resto sigue una Log-Normal (típico en economía)
        return round(math.exp(random.gauss(10.2, 0.6)), 2)

    def generate_data(self):
        data = []

        for _ in range(self.num_rows):
            age = self.generate_age()
            income = self.generate_income()

            # Gastos basados en ingresos pero con variabilidad (0.2 a 0.8 del ingreso)
            monthly_expenses = round(income * np.random.beta(5, 5) * 0.8, 2)
            
            # Límite de crédito escalado al ingreso
            credit_limit = round(income * random.uniform(0.3, 1.5), 2)
            
            # Deuda: Usamos distribución Beta para que la mayoría tenga poca deuda 
            # y unos pocos tengan mucha (cerca del límite)
            debt = round(credit_limit * np.random.beta(2, 5), 2)
            
            credit_utilization = round(debt / credit_limit, 2) if credit_limit > 0 else 0

            # Score de crédito: Penaliza la utilización alta y añade ruido
            credit_score = int(850 - (credit_utilization * 350) + random.gauss(0, 20))
            credit_score = max(300, min(850, credit_score))

            risk_score = round((credit_utilization * 0.7 + (1 - credit_score/850) * 0.3), 2)

            # Poisson para frecuencia de transacciones (Media de 45 al mes)
            num_transactions = np.random.poisson(lam=45)
            
            # Gamma para montos: muchas transacciones de $10-$50, pocas de $1000+
            transaction_amount = round(np.random.gamma(shape=2, scale=75), 2)
            
            # Recencia: Si usa mucho la tarjeta (num_trans), el valor de last_days debe ser bajo
            last_transaction_days = max(0, int(30 - (num_transactions / 5) + random.randint(-2, 2)))

            # Fraude: Más probable en transacciones grandes con bajo credit_score
            fraud_prob = min(0.01 + (transaction_amount / 10000) + (risk_score * 0.2), 0.8)
            is_fraud = 1 if random.random() < fraud_prob else 0

            # Default: Relacionado con utilization y risk_score
            defaulted = 1 if risk_score > 0.75 and random.random() < 0.4 else 0

            country = random.choices(["Colombia", "USA", "Spain", "Mexico"], weights=[40, 30, 20, 10])[0]
            
            # El tipo de cuenta suele depender de la edad/ingresos (simplificado)
            account_type = "Premium" if income > 100000 else random.choice(["Savings", "Checking"])

            row = {
                "id": str(uuid.uuid4()),
                "age": age,
                "income": income,
                "monthly_expenses": monthly_expenses,
                "credit_limit": credit_limit,
                "debt": debt,
                "credit_utilization": credit_utilization,
                "credit_score": credit_score,
                "risk_score": risk_score,
                "transaction_amount": transaction_amount,
                "is_fraud": is_fraud,
                "defaulted": defaulted,
                "num_transactions": int(num_transactions),
                "account_balance": round(income * np.random.beta(2, 2) * 0.5, 2),
                "loan_amount": round(debt * random.uniform(1.1, 1.8), 2),
                "gender": random.choice(["M", "F", "NB"]),
                "country": country,
                "account_type": account_type,
                "years_with_bank": max(0, min(age - 18, random.randint(0, 25))),
                "late_payments": int(risk_score * random.randint(0, 12)),
                "has_mortgage": 1 if age > 30 and income > 50000 and random.random() < 0.3 else 0,
                "has_car_loan": 1 if income > 30000 and random.random() < 0.4 else 0,
                "employment_years": max(0, min(age - 18, int(random.gauss(10, 5)))),
                "savings": round(income * np.random.beta(1, 4), 2),
                "investments": round(income * np.random.beta(1, 6), 2) if income > 40000 else 0,
                "num_credit_cards": random.randint(1, 6) if income > 20000 else 1,
                "last_transaction_days": last_transaction_days,
                "avg_transaction": round(transaction_amount * random.uniform(0.8, 1.2), 2),
                "max_transaction": round(transaction_amount * random.uniform(2, 10), 2),
                "min_transaction": round(transaction_amount * random.uniform(0.01, 0.2), 2)
            }

            data.append(row)

        return data