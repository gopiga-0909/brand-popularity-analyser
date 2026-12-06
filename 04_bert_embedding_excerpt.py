"""
Extracted from project PDF, printed pages 28–29.
The PDF uses SentenceTransformer('all-MiniLM-L6-v2') for review embeddings.
The imported class is not shown in the package list on page 24.
"""
def BERT():
    # Load CSV
    df = pd.read_csv('static/dataset/dataset.csv')
    # Only needed columns
    df = df[['Customer ID', 'Product ID', 'Review']]
    df = df.head()
    # Load BERT model (small, fast model)
    model = SentenceTransformer('all-MiniLM-L6-v2')
    # Encode Reviews to BERT embeddings
    embeddings = model.encode(df['Review'].tolist())

    # Convert embeddings to DataFrame
    bert_df = pd.DataFrame(embeddings)
    # Add Customer ID and Product ID back
    bert_df['Customer ID'] = df['Customer ID']
    bert_df['Product ID'] = df['Product ID']
