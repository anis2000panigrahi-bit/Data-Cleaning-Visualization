from src.load_data import load_dataset
from src.clean_data import clean_dataset
from src.visualize import create_visuals
from src.insights import generate_insights

def main():
    try:
        # Load data
        df = load_dataset("data/dataset.csv")
        print("Original Data:\n", df)

        # Clean data
        df_cleaned = clean_dataset(df)
        print("\nCleaned Data:\n", df_cleaned)

        # Generate visuals (saved as images)
        create_visuals(df_cleaned)
        print("\nGraphs saved in 'output/' folder")

        # Generate insights
        generate_insights(df_cleaned)

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()