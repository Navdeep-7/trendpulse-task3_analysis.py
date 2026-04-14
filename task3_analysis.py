import pandas as pd

# Step 1: Load CSV file
df = pd.read_csv("C:\\Users\\PRASAD\\OneDrive\\Desktop\\Project_file\\data\\trends_clean_20260414.csv")

print("="*50)
print("📊 Task 3 - Data Analysis")
print("="*50)

# Step 2: Total number of stories
print("\nTotal Stories:", len(df))

# Step 3: Category distribution
print("\nCategory Count:")
print(df["category"].value_counts())

# Step 4: Top 5 highest scoring stories
print("\nTop 5 Highest Score:")
print(df.sort_values(by="score", ascending=False)[["title", "score"]].head())

# Step 5: Top 5 most commented stories
print("\nTop 5 Most Comments:")
print(df.sort_values(by="num_comments", ascending=False)[["title", "num_comments"]].head())

# Step 6: Average score
print("\nAverage Score:")
print(df["score"].mean())

# Step 7: Average score per category
print("\nAverage Score per Category:")
print(df.groupby("category")["score"].mean())

# Step 8: Correlation between score and comments
print("\nCorrelation (Score vs Comments):")
print(df["score"].corr(df["num_comments"]))

print("\n✅ Task 3 Completed")