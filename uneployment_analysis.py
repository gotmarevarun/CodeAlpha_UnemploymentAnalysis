import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Unemployment_Rate_upto_11_2020.csv")
df.columns = df.columns.str.strip()
df.rename(columns={"Region": "State"}, inplace=True)
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True, errors="coerce")

print("\nSummary statistics:")
print(df.describe())

pre_covid = df[df["Date"] < "2020-03-01"]["Estimated Unemployment Rate (%)"].mean()
covid_period = df[(df["Date"] >= "2020-03-01") & (df["Date"] <= "2020-09-01")]["Estimated Unemployment Rate (%)"].mean()

print(f"📊 Avg Unemployment Pre-Covid: {pre_covid:.2f}%")
print(f"📊 Avg Unemployment During Covid Lockdown: {covid_period:.2f}%")

df["Month"] = df["Date"].dt.month
pivot = df.pivot_table(index="State", columns="Month", values="Estimated Unemployment Rate (%)", aggfunc="mean")

fig, axes = plt.subplots(2, 2, figsize=(16, 12))

sns.lineplot(
    data=df, x="Date", y="Estimated Unemployment Rate (%)", hue="State", legend=False, ax=axes[0,0]
)
axes[0,0].set_title("Unemployment Rate Over Time (State-wise)")
axes[0,0].set_xlabel("Date")
axes[0,0].set_ylabel("Unemployment Rate (%)")

df.groupby("Date")["Estimated Unemployment Rate (%)"].mean().plot(
    color="red", linewidth=2, ax=axes[0,1]
)
axes[0,1].set_title("National Average Unemployment Rate Over Time")
axes[0,1].set_xlabel("Date")
axes[0,1].set_ylabel("Unemployment Rate (%)")

sns.boxplot(
    data=df, x="Month", y="Estimated Unemployment Rate (%)", ax=axes[1,0], palette="coolwarm"
)
axes[1,0].set_title("Monthly Distribution of Unemployment Rates")
axes[1,0].set_xlabel("Month")
axes[1,0].set_ylabel("Unemployment Rate (%)")

sns.heatmap(
    pivot, cmap="coolwarm", annot=True, fmt=".1f", ax=axes[1,1]
)
axes[1,1].set_title("Seasonal Unemployment Trends (State vs Month)")
axes[1,1].set_xlabel("Month")
axes[1,1].set_ylabel("State")

plt.tight_layout()
plt.show()
