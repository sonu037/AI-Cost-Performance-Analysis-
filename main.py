import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create the Python dictionary with all the collected data.
# np.nan is used for missing numerical data points.
ai_data = {
    "Model Name": [
        "GPT-5", "Gemini 2.5 Pro", "Claude 4 Opus", "Llama 4 (Maverick)", "Grok-4",
        "DeepSeek R1", "Mistral Large 2", "Qwen2 (72B)", "SeaLLM", "Nemotron-4 (340B)",
        "Reka Core", "Command R+", "DBRX", "Claude 4 Sonnet"
    ],
    "Company": [
        "OpenAI", "Google", "Anthropic", "Meta", "xAI", "DeepSeek AI", "Mistral AI",
        "Alibaba", "Sea AI Lab", "NVIDIA", "Reka AI", "Cohere", "Databricks", "Anthropic"
    ],
    "Input_Cost_per_1M_Tokens": [
        1.25, 3.00, 15.00, 0.35, 3.00, 0.55, 0.40, 0.0, 0.0, 0.0, 2.50, 2.50, 0.0, 3.00
    ],
    "Output_Cost_per_1M_Tokens": [
        10.00, 10.00, 75.00, 0.45, 15.00, 2.19, 2.00, 0.0, 0.0, 0.0, 10.00, 10.00, 0.0, 15.00
    ],
    "Performance_Elo": [
        1310, 1285, 1298, 1275, 1260, 1255, 1240, 1248, np.nan, 1230, 1225, 1235, 1220, 1250
    ],
    "Training_Energy_GWh": [
        2.0, 1.5, np.nan, 1.2, np.nan, np.nan, np.nan, 0.9, np.nan, np.nan, np.nan, np.nan, 0.6, np.nan
    ]
}
# Convert the dictionary into a Pandas DataFrame.
df = pd.DataFrame(ai_data)

# Save the raw data to a CSV file for reference.
df.to_csv("ai_model_data.csv", index=False)

# --- Data Preparation (Feature Engineering) ---
# Calculate the average of the input and output cost columns.
df['Average_Cost'] = df[['Input_Cost_per_1M_Tokens', 'Output_Cost_per_1M_Tokens']].mean(axis=1)

# Calculate a Value Score (Performance per Dollar).
# A small number (0.01) is added to avoid division by zero for free models.
df['Value_Score'] = df['Performance_Elo'] / (df['Average_Cost'] + 0.01)

# Calculate an Efficiency Score (Performance per GWh of energy).
df['Efficiency_Score'] = df['Performance_Elo'] / df['Training_Energy_GWh']


# --- Affordability Score Calculation ---
# Normalize the Value_Score to a 0-1 scale.
df['Normalized_Value'] = (df['Value_Score'] - df['Value_Score'].min()) / \
                         (df['Value_Score'].max() - df['Value_Score'].min())

# Normalize the Performance_Elo to a 0-1 scale.
df['Normalized_Performance'] = (df['Performance_Elo'] - df['Performance_Elo'].min()) / \
                               (df['Performance_Elo'].max() - df['Performance_Elo'].min())

# Create the final score by averaging the two normalized scores.
df['Affordability_Score'] = (df['Normalized_Value'] + df['Normalized_Performance']) / 2


# --- Analysis and Visualization ---

# --- CHART 1: Best Value (Performance per Dollar) ---
print("\n--- Generating Chart 1: Best Value (Performance per Dollar) ---")
best_value = df.sort_values(by='Value_Score', ascending=False)
plt.figure(figsize=(10, 8))
sns.barplot(
    x='Value_Score',
    y='Model Name',
    data=best_value,
    palette='viridis'
)
# Change the x-axis to a log scale to see all values clearly.
plt.xscale('log')
plt.title('AI Models: Best Value (Performance per Dollar)')
plt.xlabel("Value Score (Higher is Better) - Log Scale")
plt.ylabel("Model Name")
# Save the figure to a file instead of showing it
plt.savefig('best_performance_per_doller_chart.png', bbox_inches='tight')
plt.close() # Close the figure to free up memory



# --- CHART 2: Most Affordable (Performance + Value) ---
print("\n--- Generating Chart 2: Most Affordable (Balanced Score) ---")
most_affordable = df.sort_values(by='Affordability_Score', ascending=False)
plt.figure(figsize=(10, 8))
sns.barplot(
    x='Affordability_Score',
    y='Model Name',
    data=most_affordable,
    palette='rocket'
)
plt.title('Most Affordable AI Models (Performance + Value)')
plt.xlabel('Affordability Score (Higher is Better)')
plt.ylabel('Model Name')
# Save the second figure
plt.savefig('affordability_chart.png', bbox_inches='tight')
plt.close()