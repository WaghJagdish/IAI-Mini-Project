# search.py
# AI Concept: A* Search Algorithm for state-space planning

import heapq

class SearchEngine:
    def a_star_plan(self, action_steps_string, severity):
        """
        Uses A* Search to map out an optimal legal action sequence.
        
        State Representation: 
        Index of the current step in the extracted list.
        
        g(n) Cost metric = +1 for every step advanced.
        h(n) Heuristic metric = Distance to final step, adjusted by severity.
        """
        steps = [step.strip() for step in action_steps_string.split(";") if step.strip()]
        if not steps:
            return ["No exact steps provided."]
            
        goal_index = len(steps) - 1
        
        # Open list for A* priority queue: (f_score, g_score, current_index, path_accumulated)
        open_list = []
        heapq.heappush(open_list, (0, 0, 0, [steps[0]]))
        
        visited = set()
        
        while open_list:
            f, g, idx, path = heapq.heappop(open_list)
            
            if idx == goal_index:
                return path # Reached final goal state natively
                
            if idx in visited:
                continue
                
            visited.add(idx)
            
            # Explore valid adjacent state (forward step progression)
            next_idx = idx + 1
            if next_idx <= goal_index:
                next_step = steps[next_idx]
                
                # g(n): Actual cost from root
                new_g = g + 1
                
                # h(n): Heuristic function computing estimated cost to goal.
                # If severity is High, modify the heuristic landscape to prioritize faster evaluation.
                h = goal_index - next_idx
                
                if severity == "High":
                    h = h * 0.5 # Cheaper heuristic cost signals urgent priority
                elif severity == "Low":
                    h = h * 1.5 # Higher heuristic cost
                    
                # f(n) = g(n) + h(n)
                new_f = new_g + h
                
                new_path = list(path)
                new_path.append(next_step)
                
                heapq.heappush(open_list, (new_f, new_g, next_idx, new_path))
                
        return steps # Fallback if A* breaks
