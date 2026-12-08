import re
def data_preprocessing(text):
     # Step 1: Convert to lowercase
    text = text.lower()
    # Step 2: Remove punctuation
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    # Step 3: Remove extra spaces
    text = " ".join(text.split())
    # Step 4: Tokenization
    tokens = text.split()
    return tokens