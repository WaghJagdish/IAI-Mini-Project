# csp.py
# AI Concept: Constraint Satisfaction Problem (CSP)

class LegalCSP:
    def validate_action(self, required_age_group, required_location, user_age=18, user_loc="India"):
        """
        Evaluate dataset constraints via simple backtracking logic parameters.
        """
        constraints = []
        
        # Evaluate Age Constraint
        if required_age_group == "18+":
            if user_age < 18:
                constraints.append("CONSTRAINT FAILED: Underage user. Guardian representation required.")
        elif required_age_group == "<18":
            if user_age >= 18:
                constraints.append("CONSTRAINT FAILED: Provision applicable primarily to minors.")
                
        # Evaluate Jurisdiction Constraint
        if required_location.lower() != "india" and user_loc.lower() != required_location.lower():
            constraints.append(f"CONSTRAINT FAILED: Jurisdiction mismatch. Required: {required_location}")
            
        if not constraints:
            return "CONSTRAINT METRICS SUCCESS: Ready to proceed within jurisdiction bindings."
            
        return " | ".join(constraints)
