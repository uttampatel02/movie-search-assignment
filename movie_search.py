import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset and create embeddings (global for testing)
df = pd.read_csv('movies.csv')

# Load the Sentence Transformer model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Convert the plot of the movies into embeddings
movie_embeddings = model.encode(df['plot'].tolist(), convert_to_tensor=False)


def search_movies(query, top_n=5):
    """
    Search for movies based on a query using semantic similarity.
    
    Args:
        query (str): The search query
        top_n (int): Number of top results to return
        
    Returns:
        pd.DataFrame: DataFrame with columns ['title', 'plot', 'similarity']
                     sorted by similarity score in descending order
    """
    # Encode the query
    query_embedding = model.encode([query], convert_to_tensor=False)
    
    # Calculate cosine similarity between query and all movie embeddings
    similarities = cosine_similarity(query_embedding, movie_embeddings)[0]
    
    # Create a DataFrame with movies and their similarity scores
    results_df = df.copy()
    results_df['similarity'] = similarities
    
    # Sort by similarity score in descending order and get top_n results
    results_df = results_df.sort_values('similarity', ascending=False).head(top_n)
    
    # Reset index for clean output
    results_df = results_df.reset_index(drop=True)
    
    return results_df[['title', 'plot', 'similarity']]


# Test the function
if __name__ == "__main__":
    # Test with the specified query
    query = "spy thriller in Paris"
    results = search_movies(query, top_n=3)
    print(f"Search results for: '{query}'")
    print(results)
    print(f"\nTop result: {results.iloc[0]['title']}")
    print(f"Similarity score: {results.iloc[0]['similarity']:.4f}")