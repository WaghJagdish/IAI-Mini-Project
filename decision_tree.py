# decision_tree.py
# AI Concept: Decision Tree (Learning Concept Simulation)

class SimpleDecisionTree:
    def evaluate(self, issue_type, severity):
        """
        A simulated predefined Tree traversing nodes based on dataset variables
        to output the designated conceptual action path.
        """
        if issue_type == "Criminal":
            if severity == "High":
                return "Branch: Immediate Criminal Danger -> Assign Police Priority Protocol"
            elif severity == "Cognizable":
                return "Branch: Cognizable Criminal Offence -> Assign Statutory FIR Processing Protocol"
            else:
                return "Branch: Standard Criminal -> Assign Standard Investigation Protocol"
        else: # Civil
            if severity == "High":
                return "Branch: Critical Civil Dispute -> Assign Urgent Restitution Protocol"
            else:
                return "Branch: Standard Civil Issue -> Assign Mediation/Compliance Protocol"
