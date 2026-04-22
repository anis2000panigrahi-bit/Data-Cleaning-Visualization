import matplotlib.pyplot as plt
import seaborn as sns
import os

def create_visuals(df):

    os.makedirs("output", exist_ok=True)

    # Bar Chart
    plt.figure()
    sns.barplot(x='Name', y='Math', data=df)
    plt.title("Math Scores")
    plt.tight_layout()
    plt.savefig("output/math_scores.png")
    plt.close()

    # Histogram
    plt.figure()
    plt.hist(df['Science'])
    plt.title("Science Score Distribution")
    plt.tight_layout()
    plt.savefig("output/science_hist.png")
    plt.close()

    # Gender Count
    plt.figure()
    sns.countplot(x='Gender', data=df)
    plt.title("Gender Count")
    plt.tight_layout()
    plt.savefig("output/gender_count.png")
    plt.close()

    # Heatmap
    plt.figure()
    sns.heatmap(df[['Age','Math','Science']].corr(), annot=True)
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig("output/heatmap.png")
    plt.close()