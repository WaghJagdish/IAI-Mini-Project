# AI Self Legal Awareness Platform (Advanced Edition)

An intelligent Python/Flask application bridging the gap between raw legal datasets and structured artificial intelligence problem-solving modalities.

## 🧠 Core AI Concepts Successfully Implemented

### 1. Semantic Embeddings & Cosine Similarity (`app.py`)
- Migrated from generic string intersection to dense vector representations using **Sentence Transformers** (`all-MiniLM-L6-v2`).
- The application evaluates cosine similarity metrics across vectors to map vague user inputs (like *"police refusing to listen to me"*) to strict dataset clusters (like `"FIR not registered"`).

### 2. A* Search Algorithm (`search.py`)
- Upgraded the path-planning component to utilize an $A^*$ (A-Star) sequence pathfinder.
- Evaluates cost-graphing where uniform step cost $g(n) = 1$ is dynamically balanced against a priority heuristic $h(n)$ derived from the legal severity weight of the classification (e.g. `High` severity paths are computationally weighted to reach goals preferentially).

### 3. Rule-Based System (`rules.py`)
- Employs strict categorical Forward Chaining inference relying on bounded evaluation metrics determined by the embedding match.

### 4. Constraint Satisfaction Problem (CSP) (`csp.py`)
- Filters out dynamically mapped variables checking logical constraints such as age limitations vs demographic bounds. 

### 5. Deterministic Decision Tree (`decision_tree.py`)
- Structurally segments incoming embeddings classifications into specific hardcoded logic boundaries determining physical, civil, or systematic routing.

## 🚀 How to Run Locally

### Requirements
Ensure you have Python 3 installed. You will need to install the required Deep Learning modules for Semantic Search.
```bash
python -m venv venv
venv\Scripts\activate   # Or source venv/bin/activate on Mac/Linux
pip install -r requirements.txt
```

### Run
Ensure no other instance of Flask is running on port `5000` (Use `Ctrl+C` if there is), then execute:
```bash
python app.py
```
*Note: The first execution will download an ~80MB PyTorch model utilized by SentenceTransformer.*

Access via browser at `http://127.0.0.1:5000`.
