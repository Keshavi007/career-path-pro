import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "college_student_placement_dataset.csv")

def load_data():
    return pd.read_csv(DATA_PATH)

def plot_distribution(df, column):
    plt.figure(figsize=(6,4))
    sns.histplot(df[column], kde=True)
    plt.title(f"Distribution of {column}")
    plt.show()

def plot_correlation_heatmap(df):
    numeric_df = df.select_dtypes(include=["int64", "float64"])
    plt.figure(figsize=(10,8))
    sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Correlation Heatmap")
    plt.show()

def plot_placement_boxplot(df, feature):
    plt.figure(figsize=(6,4))
    sns.boxplot(x="Placement", y=feature, data=df)
    plt.title(f"{feature} vs Placement")
    plt.show()

if __name__ == "__main__":
    df = load_data()
    plot_distribution(df, "CGPA")
    plot_distribution(df, "IQ")
    plot_correlation_heatmap(df)
    plot_placement_boxplot(df, "CGPA")

