import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
print("Program started")

# Load dataset
df = pd.read_csv("data/website_traffic.csv")

print("\n===== WEBSITE TRAFFIC ANALYSIS =====\n")

# Basic Information
print("Dataset Overview:")
print(df.head())

# Key Metrics
avg_page_views = df["page_views"].mean()
avg_session_duration = df["session_duration"].mean()

print(f"\nAverage Page Views: {avg_page_views:.2f}")
print(f"Average Session Duration: {avg_session_duration:.2f} seconds")

# Drop-off Analysis
drop_off_count = df["drop_off"].value_counts()

print("\nDrop-Off Analysis:")
print(drop_off_count)

# Most Visited Pages
page_counts = df["page"].value_counts()

print("\nPage Visit Counts:")
print(page_counts)

# Visualization 1: Page Visits
plt.figure(figsize=(8,5))
sns.countplot(data=df, x="page")
plt.title("Most Visited Pages")
plt.savefig("page_visits.png")
plt.show()

# Visualization 2: Session Duration
plt.figure(figsize=(8,5))
sns.histplot(df["session_duration"], bins=5, kde=True)
plt.title("Session Duration Distribution")
plt.savefig("session_duration.png")
plt.show()

# Visualization 3: Drop-Off Rate
plt.figure(figsize=(6,6))
drop_off_count.plot(kind="pie", autopct="%1.1f%%")
plt.ylabel("")
plt.title("Drop-Off Distribution")
plt.savefig("dropoff_rate.png")
plt.show()

# User Journey Mapping
journey = df.groupby("page")["page_views"].mean()

print("\nUser Journey Insights:")
print(journey)

print("\nAnalysis Completed Successfully!")