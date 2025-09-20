# 🤖 The Hidden Costs of AI: A Data-Driven Analysis (September 2025)

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python)
![Pandas](https://img.shields.io/badge/Pandas-1.5-150458?style=for-the-badge&logo=pandas)
![Seaborn](https://img.shields.io/badge/Seaborn-0.13-02B4E6?style=for-the-badge&logo=seaborn)

## 📌 Project Overview

As an aspiring AI researcher, I wanted to look beyond performance benchmarks to understand the true cost of using today's top Large Language Models (LLMs). This project is a comprehensive analysis of 14 leading LLMs, comparing them across three key dimensions: **Performance**, **Financial Cost**, and **Environmental Impact**.

The goal was to answer a simple question: **Which AI model offers the best overall value in 2025?**

---

## 📊 Key Findings & Visualizations

The analysis revealed surprising insights into the trade-offs between cost, power, and sustainability.

### 1. Best Value (Performance per Dollar)

Open-source, self-hosted models offer a massive "performance per dollar" advantage, but this can be misleading as it doesn't account for hardware costs. This chart uses a logarithmic scale to visualize the vast differences in value.

![Best Value Chart](best_performance_per_doller_chart.png)

### 2. The "Affordability" Score (Performance + Value)

I created a custom "Affordability Score" that balances raw performance with cost-effectiveness. This provides a more nuanced view of which models are the most practical choices. The results show that some mid-tier models provide the best all-around value.

![Affordability Chart](affordability_chart.png)

---

## 🛠️ Tech Stack

* **Language:** Python
* **Libraries:** Pandas (for data manipulation), NumPy (for numerical operations), Seaborn & Matplotlib (for data visualization).

## 🚀 How to Run

1.  Clone this repository.
2.  Ensure you have the required libraries installed (`pip install pandas numpy seaborn matplotlib`).
3.  Run the `main.py` script. The script will generate the analysis and save the plots as `.png` files.