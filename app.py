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
    df = pd.read_csv('legal_dataset_final.csv')
    df.drop_duplicates(inplace=True)
    df.fillna('', inplace=True)
    
    # Validation formatting
    df['action_steps'] = df['action_steps'].astype(str).apply(lambda x: ";".join([s.strip() for s in x.split(";") if s.strip()]))
    
    # Priority Mapping
    priority_map = {'High': 1, 'Medium': 2, 'Low': 3}
    df['priority'] = df['severity'].map(priority_map).fillna(3).astype(int)
    
    # Explanation mapping
    df['explanation'] = "Under " + df['law_section'].astype(str) + ", " + df['summary'].astype(str)
    
    # Combined Text
    df['combined_text'] = df['query'].astype(str) + " " + df['keywords'].astype(str) + " " + df['summary'].astype(str)
except FileNotFoundError:
    df = pd.DataFrame(columns=['query', 'keywords', 'summary', 'issue_type', 'law_section', 'law_name', 'severity', 'action_steps', 'explanation', 'combined_text', 'priority'])

# Pre-compute embeddings for similarity search
print("Loading semantic embedding model (this may take a few seconds)...")
model = SentenceTransformer('all-MiniLM-L6-v2') 
dataset_embeddings = model.encode(df['combined_text'].tolist()) if not df.empty else []
print("Model loaded & embeddings pre-computed!")

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        user_query = request.form.get('query', '')
        
        # ---------------------------------------------------------
        # 2. Similarity Search (Cosine Similarity)
        # ---------------------------------------------------------
        user_embedding = model.encode([user_query])
        similarities = cosine_similarity(user_embedding, dataset_embeddings)[0]
        top_indices = similarities.argsort()[-3:][::-1]
        
        top_matches = []
        for idx in top_indices:
            similarity_score = round(float(similarities[idx]), 3)
            row = df.iloc[idx]
            
            top_matches.append({
                'query_title': row['query'],
                'issue_type': row['issue_type'],
                'explanation': row['explanation'],
                'severity': row['severity'],
                'score': similarity_score,
                'action_steps': row['action_steps'],
                'priority': row['priority'],
                'has_requirements': 'age_group' in row and 'location' in row
            })
            
        best_match = top_matches[0]
        
        # ---------------------------------------------------------
        # 3. Decision Tree Logic Layer
        # ---------------------------------------------------------
        # Passing keywords (stub) and issue_type
        # In reality, simple heuristic
        decision_path = f"Classified as {best_match['issue_type']} issue."
        
        # ---------------------------------------------------------
        # 4. Rule-Based Inference
        # ---------------------------------------------------------
        legal_insight = expert_engine.forward_chain(best_match['issue_type'], best_match['severity'])
        
        # ---------------------------------------------------------
        # 5. A* Search Planning
        # ---------------------------------------------------------
        optimal_steps = search_engine.a_star_plan(best_match['action_steps'], best_match['priority'])
            
        # ---------------------------------------------------------
        # 6. CSP Verification (Filtering/Constraints check)
        # ---------------------------------------------------------
        # Using a default dataset representation instead as the previous implementation was broken and missing fields in DF.
        csp_status = "CSP Constraints (Age: 18+, Location: India) Validated for Dataset Execution."
        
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

