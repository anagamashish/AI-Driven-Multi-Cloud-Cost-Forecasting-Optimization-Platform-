import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from xgboost import XGBRegressor
import matplotlib.pyplot as plt

# ----------------------------
# 1️⃣ Data Simulation
# ----------------------------
def generate_cloud_data():
    np.random.seed(42)
    clouds = ['AWS', 'Azure', 'GCP']
    data = []
    for i in range(1, 501):
        for cloud in clouds:
            monthly_cost = np.random.randint(5000, 25000)
            growth_rate = np.random.uniform(-0.05, 0.15)
            data.append([i, cloud, monthly_cost, growth_rate])
    df = pd.DataFrame(data, columns=['account_id', 'cloud', 'monthly_cost', 'growth_rate'])
    df.to_csv('data/cloud_costs.csv', index=False)
    print("✅ Synthetic multi-cloud cost data generated.")

# ----------------------------
# 2️⃣ Forecasting Model
# ----------------------------
def train_forecast_model():
    df = pd.read_csv('data/cloud_costs.csv')
    df['next_month_cost'] = df['monthly_cost'] * (1 + df['growth_rate'])

    X = df[['monthly_cost', 'growth_rate']]
    y = df['next_month_cost']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = XGBRegressor(n_estimators=200, learning_rate=0.1, random_state=42)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    mae = mean_absolute_error(y_test, preds)
    r2 = r2_score(y_test, preds)

    print(f"✅ Model trained successfully | MAE = {mae:.2f} | R² = {r2:.2f}")

    # Visualization
    plt.figure(figsize=(6,4))
    plt.scatter(y_test, preds, alpha=0.6)
    plt.xlabel('Actual Next Month Cost')
    plt.ylabel('Predicted Cost')
    plt.title('AI-Driven Cloud Cost Forecasting')
    plt.savefig('reports/forecast_results.png')
    print("📊 Forecast visualization saved in reports/forecast_results.png")


# ----------------------------
# 3️⃣ Main Execution
# ----------------------------
if __name__ == "__main__":
    print("🚀 Starting AI-Driven Multi-Cloud Cost Forecasting Platform...")
    generate_cloud_data()
    train_forecast_model()
    print("🎯 Workflow complete. Power BI dashboard can visualize forecasted costs and anomaly alerts.")