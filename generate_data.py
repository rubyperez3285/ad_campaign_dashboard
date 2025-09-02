import pandas as pd
import numpy as np

# Random seed for reproducibility
np.random.seed(42)

# Settings
n_rows = 200  # how many campaign records you want
channels = ["Search", "Social", "Display", "Video"]
audiences = ["Gen Z", "Millennial", "Gen X", "Boomer"]

# Generate data
data = {
    "Date": pd.date_range(start="2025-01-01", periods=n_rows, freq="D"),
    "Channel": np.random.choice(channels, size=n_rows),
    "Audience": np.random.choice(audiences, size=n_rows),
    "Impressions": np.random.randint(1000, 10000, size=n_rows),
    "Clicks": np.random.randint(50, 2000, size=n_rows),
    "Conversions": np.random.randint(5, 200, size=n_rows),
    "Spend": np.random.uniform(100, 5000, size=n_rows).round(2)
}

df = pd.DataFrame(data)

# Calculate KPIs
df["CTR"] = (df["Clicks"] / df["Impressions"]).round(3)
df["Conversion_Rate"] = (df["Conversions"] / df["Clicks"]).round(3)
df["CPA"] = (df["Spend"] / df["Conversions"]).round(2)

# Assume average revenue per conversion = $120
avg_revenue_per_conversion = 120
df["ROAS"] = ((df["Conversions"] * avg_revenue_per_conversion) / df["Spend"]).round(2)

# Save dataset
df.to_csv("campaign_data.csv", index=False)
print("✅ Dataset generated and saved as campaign_data.csv")
print(df.head())
