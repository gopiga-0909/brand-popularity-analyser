"""
Extracted from project PDF, printed pages 31–34.
The excerpt uses df columns Sentiment, Predicted_Sentiment,
Positive Aspect Terms, Negative Aspect Terms and Product ID.
The PDF's package list does not show seaborn as sns.
"""
def feature():
    msg = ""
    cnt = 0
    filename = 'static/dataset/dataset.csv'
    df = pd.read_csv(filename)
    df = df.head(10)
    df = df[['Customer ID', 'Product ID', 'Review']]

    # TF-IDF Vectorization
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(df['Review'])
    # Convert TF-IDF result to a DataFrame
    tfidf_df = pd.DataFrame(
        tfidf_matrix.toarray(),
        columns=vectorizer.get_feature_names_out()
    )
    # Optionally add Customer ID and Product ID for clarity
    tfidf_df['Customer ID'] = df['Customer ID']
    tfidf_df['Product ID'] = df['Product ID']
    data_tfidf = tfidf_df.to_dict(orient='records')
    features = vectorizer.get_feature_names_out()

    # Sentiment Distribution
    plt.figure(figsize=(6, 4))
    sns.countplot(data=df, x='Sentiment', palette='viridis')
    plt.title('Original Sentiment Distribution')
    plt.xlabel('Sentiment')
    plt.ylabel('Number of Reviews')
    plt.savefig('static/graph/g1.png')

    # Predicted vs Original Sentiment
    plt.figure(figsize=(6, 4))
    sns.countplot(data=df, x='Predicted_Sentiment', palette='coolwarm')
    plt.title('Predicted Sentiment Distribution')
    plt.xlabel('Predicted Sentiment')
    plt.ylabel('Number of Reviews')
    plt.savefig('static/graph/g2.png')

    # Word Clouds for Positive and Negative Aspects
    positive_text = " ".join(df['Positive Aspect Terms'].dropna().tolist())
    negative_text = " ".join(df['Negative Aspect Terms'].dropna().tolist())
    wordcloud_pos = WordCloud(
        width=800, height=400, background_color='white', colormap='Greens'
    ).generate(positive_text)
    wordcloud_neg = WordCloud(
        width=800, height=400, background_color='white', colormap='Reds'
    ).generate(negative_text)

    # Positive Aspects
    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud_pos, interpolation='bilinear')
    plt.axis('off')
    plt.title('Positive Aspects WordCloud')
    plt.savefig('static/graph/g3.png')

    # Negative Aspects
    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud_neg, interpolation='bilinear')
    plt.axis('off')
    plt.title('Negative Aspects WordCloud')
    plt.savefig('static/graph/g4.png')

    # Group by Product and Sentiment
    product_sentiment_counts = df.groupby(
        ['Product ID', 'Sentiment']
    ).size().reset_index(name='Count')

    # Create a grouped barplot
    plt.figure(figsize=(14, 7))
    sns.barplot(
        data=product_sentiment_counts, x='Product ID', y='Count',
        hue='Sentiment', palette='Set2'
    )
    plt.title('Sentiment Distribution per Product', fontsize=18)
    plt.xlabel('Product', fontsize=14)
    plt.ylabel('Number of Reviews', fontsize=14)
    plt.xticks(rotation=45, ha='right')
    plt.legend(title='Sentiment')
    plt.tight_layout()

    # Check column names
    print(df.columns.tolist())

    # Calculate percentage distribution
    product_sentiment_counts = df.groupby(
        ['Product ID', 'Sentiment']
    ).size().reset_index(name='Count')
    total_reviews_per_product = product_sentiment_counts.groupby(
        'Product ID'
    )['Count'].transform('sum')
    product_sentiment_counts['Percentage'] = (
        product_sentiment_counts['Count'] / total_reviews_per_product
    ) * 100

    plt.figure(figsize=(14, 7))
    sns.barplot(
        data=product_sentiment_counts, x='Product ID', y='Percentage',
        hue='Sentiment', palette='Set2'
    )
    plt.title('Sentiment Percentage Distribution per Product', fontsize=18)
    plt.xlabel('Product', fontsize=14)
    plt.ylabel('Percentage of Reviews (%)', fontsize=14)
    plt.xticks(rotation=45, ha='right')
    plt.legend(title='Sentiment')
    plt.tight_layout()
    plt.savefig('static/graph/g6.png')

    sentiment_counts = df.groupby(
        ['Product ID', 'Sentiment']
    ).size().unstack(fill_value=0)
    sentiment_percentages = sentiment_counts.div(
        sentiment_counts.sum(axis=1), axis=0
    ) * 100

    sentiment_percentages.plot(
        kind='bar', stacked=True, figsize=(14, 7), colormap='Set2'
    )
    plt.title('Sentiment Distribution per Product (100% Stacked)', fontsize=18)
    plt.ylabel('Percentage (%)')
    plt.xlabel('Product')
    plt.legend(title='Sentiment', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
