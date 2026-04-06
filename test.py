import pandas as pd
from search import SearchEngine
import re

df = pd.read_csv('dataset.csv')
df.fillna('', inplace=True)

query = "FIR not registered"
words = re.findall(r'\b\w+\b', query.lower())

search_engine = SearchEngine()

matched_row = None
for index, row in df.iterrows():
    row_keywords = [k.strip().lower() for k in str(row['keywords']).split(' ')]
    if set(row_keywords).intersection(set(words)):
        matched_row = row
        break

if matched_row is not None:
    raw_actions = matched_row['action_steps']
    steps = search_engine.get_steps(raw_actions)
    print("Steps:", steps)
else:
    print("No match")
