"""
Extracted from project PDF, printed pages 26–28.
Some names used by the original excerpt are defined elsewhere or are missing.
"""
# The PDF shows this data-loading section under "Training".
def load_data():
    msg = ""
    filename = 'static/dataset/dataset.csv'
    data1 = pd.read_csv(filename, header=0)
    data2 = list(data1.values.flatten())
    data = []
    i = 0
    sd = len(data1)
    rows = len(data1.values)
    for ss in data1.values:
        cnt = len(ss)
        data.append(ss)
        i += 1
    cols = cnt
    stop_words = set(stopwords.words('english'))
    ps = PorterStemmer()

# Function to preprocess reviews
def preprocess_review(review):
    # Convert to lowercase
    review = review.lower()
    # Remove punctuation and numbers
    review = re.sub(r'[^a-zA-Z\s]', '', review)
    # Tokenize the review
    tokens = word_tokenize(review)
    # Remove stopwords
    tokens = [word for word in tokens if word not in stop_words]
    # Stem the words
    tokens = [ps.stem(word) for word in tokens]
    # Return the processed review as a space-separated string
    return ' '.join(tokens)

def preprocess():
    filename = 'static/dataset/dataset.csv'
    df = pd.read_csv(filename)
    stop_words = stopwords.words('english')
    # Tokenize
    data1 = []
    i = 0
    for ds in df.values:
        dt = []
        if i < 5:
            dt.append(ds[3])
            text = ds[3]
            text_tokens = text.split(" ")
            tokens_without_sw = [
                word for word in text_tokens if word not in stop_words
            ]
            dt.append(tokens_without_sw)
            data1.append(dt)
        i += 1

    # Stemming
    ps = PorterStemmer()
    data2 = []
    i = 0
    for ds2 in df.values:
        dt2 = []
        if i < 5:
            text2 = ds2[3]
            dt2.append(ds2[3])
            # The PDF excerpt contains: doc = nlp(text)
            # "nlp" and "text" are not defined in this function's visible excerpt.
            doc = nlp(text)
            text_tokens = text2.split(" ")
            tokens_without_sw = [
                word for word in text_tokens if word not in stop_words
            ]
            swrd = []
            for w in tokens_without_sw:
                sw = ps.stem(w)
                swrd.append(sw)
            dt2.append(swrd)
            data2.append(dt2)
        i += 1
