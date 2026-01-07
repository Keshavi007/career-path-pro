import pandas as pd

DATA_PATH = "data/college_student_placement_dataset.csv"

def load_data(path):
    # Load CSV dataset and returns a pandas DataFrame.
    df = pd.read_csv(path)
    return df

if __name__ == "__main__":
    df = load_data(DATA_PATH)
    print("Data Loaded")
    print(df.head())