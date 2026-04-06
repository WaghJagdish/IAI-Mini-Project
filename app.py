import pandas as pd
from flask import Flask, render_template, request
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import re

from rules import ExpertSystem
from search import SearchEngine
from csp import LegalCSP
from decision_tree import SimpleDecisionTree

app = Flask(__name__)

# ---------------------------------------------------------
# 1. AI initialization & Semantic Embeddings (Sentence Transformers)
# ---------------------------------------------------------
expert_engine = ExpertSystem()
search_engine = SearchEngine()
csp_solver = LegalCSP()
tree_classifier = SimpleDecisionTree()

# Load Dataset
try: 
    df = pd.read_csv('dataset.csv')
    df.fillna('', inplace=True)
except FileNotFoundError:
    df = pd.DataFrame(columns=['query', 'keywords', 'issue_type', 'law_section', 'law_name', 'severity', 'age_group', 'location', 'action_steps'])

# Pre-compute embeddings for similarity search
# Combine query and keywords to form the semantic representation of each row
corpus = df['query'] + " " + df['keywords']
print("Loading semantic embedding model (this may take a few seconds)...")
model = SentenceTransformer('all-MiniLM-L6-v2') 
dataset_embeddings = model.encode(corpus.tolist())
print("Model loaded & embeddings pre-computed!")

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        user_query = request.form.get('query', '')
        
        # ---------------------------------------------------------
        # 2. Similarity Search (Cosine Similarity)
        # ---------------------------------------------------------
        # Convert user query to vector space
        user_embedding = model.encode([user_query])
        
        # Calculate similarities against all pre-computed dataset cases
        similarities = cosine_similarity(user_embedding, dataset_embeddings)[0]
        
        # Retrieve Top 3 indices
        top_indices = similarities.argsort()[-3:][::-1]
        
        top_matches = []
        for rank, idx in enumerate(top_indices):
            similarity_score = round(float(similarities[idx]), 3)
            row = df.iloc[idx]
            
            top_matches.append({
                'query_title': row['query'],
                'issue_type': row['issue_type'],
                'law_section': row['law_section'],
                'severity': row['severity'],
                'score': similarity_score,
                'action_steps': row['action_steps'],
                'age_group': row['age_group'],
                'location': row['location']
            })
            
        best_match = top_matches[0]
        
        # ---------------------------------------------------------
        # 3. Decision Tree Logic Layer
        # ---------------------------------------------------------
        decision_path = tree_classifier.evaluate(best_match['issue_type'], best_match['severity'])
        
        # ---------------------------------------------------------
        # 4. Rule-Based Inference
        # ---------------------------------------------------------
        legal_insight = expert_engine.forward_chain(best_match['issue_type'], best_match['severity'])
        
        # ---------------------------------------------------------
        # 5. A* Search Planning
        # ---------------------------------------------------------
        optimal_steps = search_engine.a_star_plan(best_match['action_steps'], best_match['severity'])
            
        # ---------------------------------------------------------
        # 6. CSP Verification (Filtering/Constraints check)
        # ---------------------------------------------------------
        csp_status = csp_solver.validate_action(best_match['age_group'], best_match['location'], user_age=18, user_loc="India")
        
        result_data = {
            'user_query': user_query,
            'top_matches': top_matches,
            'best_match': best_match,
            'decision_path': decision_path,
            'insight': legal_insight,
            'optimal_steps': optimal_steps,
            'csp_status': csp_status
        }
        
        return render_template('index.html', result=result_data)

    return render_template('index.html', result=None)

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
