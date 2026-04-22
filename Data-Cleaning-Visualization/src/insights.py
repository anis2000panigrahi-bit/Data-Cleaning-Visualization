def generate_insights(df):

    print("\n--- Insights ---")

    # Average scores
    print(f"Average Math Score: {df['Math'].mean():.2f}")
    print(f"Average Science Score: {df['Science'].mean():.2f}")

    # Top performer
    top_student = df.loc[df['Math'].idxmax()]
    print(f"Top Math Performer: {top_student['Name']}")

    # Gender count
    gender_count = df['Gender'].value_counts()
    print("\nGender Distribution:")
    print(gender_count)

    # Score range insight
    print("\nMost students scored between:")
    print(f"{df['Math'].min()} and {df['Math'].max()} in Math")