from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def add_heading(doc, text, level):
    heading = doc.add_heading(text, level=level)
    return heading

def add_paragraph(doc, text):
    return doc.add_paragraph(text)

def add_code(doc, code_text):
    p = doc.add_paragraph(code_text)
    p.style = 'No Spacing'
    for run in p.runs:
        run.font.name = 'Courier New'
        run.font.size = Pt(9)
    return p

doc = Document()

# Title
title = doc.add_heading('AI Self Legal Awareness Platform', level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_heading('Project Overview', level=1)
doc.add_paragraph(
    "The AI Self Legal Awareness Platform is an intelligent agent designed to bridge the gap between "
    "natural language processing and deterministic legal advice matrices. "
    "This academic report outlines the practical integration of core Artificial Intelligence phenomena "
    "including Neural Semantic Embeddings for state extraction, Heuristic-based A* pathfinding, "
    "Forward-Chaining Rule Based expert systems, and Constraint Satisfaction Problems (CSP)."
)

doc.add_heading('1. Semantic Embeddings and Cosine Similarity', level=1)
doc.add_paragraph(
    "Instead of utilizing simplistic keyword intersection, the system translates both structured dataset cases "
    "and natural user inputs into multidimensional vector embeddings utilizing HuggingFace's 'all-MiniLM-L6-v2' "
    "transformer. Cosine similarity calculations evaluate the nearest Euclidean distance between the user's "
    "legal predicament text vector and the dataset matrix, mathematically determining the closest legal matching case."
)
code1 = """# app.py (Embedding Initialization & Search)
model = SentenceTransformer('all-MiniLM-L6-v2') 
dataset_embeddings = model.encode(corpus.tolist())

# User query transformation and similarity matching
user_embedding = model.encode([user_query])
similarities = cosine_similarity(user_embedding, dataset_embeddings)[0]
top_indices = similarities.argsort()[-3:][::-1]
"""
add_code(doc, code1)

doc.add_heading('2. A* Heuristic Search (Pathfinding Legal Steps)', level=1)
doc.add_paragraph(
    "The A* Search Algorithm evaluates the sequence of legal actions as a state-space graph node network. "
    "The algorithm relies on the cost equation f(n) = g(n) + h(n):\n"
    "• Cost g(n): Represents uniform progression (+1 cost per action step).\n"
    "• Heuristic h(n): Dynamically calculated based on categorical Severity. A 'High' severity legal issue "
    "computationally discounts the distance to the goal, artificially prioritizing immediate path traversal."
)
code2 = """# search.py (A* Implementation)
import heapq

class SearchEngine:
    def a_star_plan(self, action_steps_string, severity):
        steps = [step.strip() for step in action_steps_string.split(";") if step.strip()]
        goal_index = len(steps) - 1
        
        open_list = []
        heapq.heappush(open_list, (0, 0, 0, [steps[0]])) # (f, g, current_index, path)
        visited = set()
        
        while open_list:
            f, g, idx, path = heapq.heappop(open_list)
            
            if idx == goal_index:
                return path # Reached optimal goal state
            
            if idx in visited: continue
            visited.add(idx)
            
            next_idx = idx + 1
            if next_idx <= goal_index:
                new_g = g + 1
                h = goal_index - next_idx
                
                if severity == "High":
                    h = h * 0.5 # A* Heuristic discount for urgency
                    
                new_f = new_g + h
                
                new_path = list(path)
                new_path.append(steps[next_idx])
                heapq.heappush(open_list, (new_f, new_g, next_idx, new_path))
                
        return steps
"""
add_code(doc, code2)

doc.add_heading('3. Rule-Based Inference (Expert System)', level=1)
doc.add_paragraph(
    "Utilizing a Forward-Chaining logic engine, the system ingests specific categorical data states "
    "(such as Issue Type and Severity metadata derived from the semantic search algorithm) and sequentially applies "
    "a deterministic rule-base to fire explicit procedural legal insights."
)
code3 = """# rules.py
class ExpertSystem:
    def forward_chain(self, issue_type, severity):
        insights = []
        
        if issue_type == 'Criminal':
            insights.append("CRIMINAL MATTER DEDUCTED: Prioritize interacting strictly with police.")
        elif issue_type == 'Civil':
            insights.append("CIVIL MATTER DEDUCTED: Cases typically commence with formal legal notices.")
            
        if severity == 'High':
            insights.append("URGENT LEVEL [HIGH]: Immediate preventative or punitive legal mechanisms required.")
            
        return " | ".join(insights)
"""
add_code(doc, code3)

doc.add_heading('4. Constraint Satisfaction Problem (CSP)', level=1)
doc.add_paragraph(
    "A CSP algorithm acts alongside the main branch, validating proposed actions. Backtracking variables verify if "
    "legal progression respects dimensional parameters like age (e.g. juvenile restrictions) before approving actions."
)
code4 = """# csp.py
class LegalCSP:
    def validate_action(self, required_age_group, required_location, user_age=18, user_loc="India"):
        constraints = []
        
        if required_age_group == "18+":
            if user_age < 18:
                constraints.append("CONSTRAINT FAILED: Underage user. Guardian representation required.")
                
        if required_location.lower() != "india" and user_loc.lower() != required_location.lower():
            constraints.append(f"CONSTRAINT FAILED: Jurisdiction mismatch.")
            
        if not constraints: return "SUCCESS"
        return " | ".join(constraints)
"""
add_code(doc, code4)

doc.save('IAI_MiniProject_Documentation.docx')
print("Document generated!")
