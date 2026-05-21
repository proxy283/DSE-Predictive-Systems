import pandas as pd
import numpy as np

def generate_collaborative_recommendations():
    print("DSE Models: Initializing Movie Rating Matrix...")
    
    # Mock movie ratings data structure
    ratings_dict = {
        'User': ['Alice', 'Alice', 'Bob', 'Bob', 'Charlie', 'Charlie', 'User_Active', 'User_Active'],
        'Movie': ['Inception', 'Interstellar', 'Inception', 'The Dark Knight', 'Interstellar', 'The Dark Knight', 'Inception', 'The Dark Knight'],
        'Rating': [5.0, 4.0, 3.0, 5.0, 4.5, 4.0, 4.0, 2.0]
    }
    
    df = pd.DataFrame(ratings_dict)
    
    # Generate pivot matrix representation
    pivot_matrix = df.pivot_table(index='User', columns='Movie', values='Rating').fillna(0)
    print("Matrix pivot matrix layout completed:")
    print(pivot_matrix)
    
    # Compute similarity between Alice and User_Active
    user1 = pivot_matrix.loc['Alice'].values
    user2 = pivot_matrix.loc['User_Active'].values
    
    dot_product = np.dot(user1, user2)
    norm1 = np.linalg.norm(user1)
    norm2 = np.linalg.norm(user2)
    
    cosine_similarity = dot_product / (norm1 * norm2) if norm1 and norm2 else 0
    print(f"📊 DSE Recommendation Score (Cosine Similarity): {cosine_similarity:.4f}")

if __name__ == '__main__':
    generate_collaborative_recommendations()
