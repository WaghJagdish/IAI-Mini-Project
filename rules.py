# rules.py
# AI Concept: Rule-Based Expert System (Forward Chaining)

class ExpertSystem:
    def forward_chain(self, issue_type, severity):
        """
        Rule-based inference engine.
        Applies static IF-THEN evaluations over resolved dataset metrics.
        """
        insights = []
        
        # Rule Base conditional logic
        if issue_type == 'Criminal':
            insights.append("CRIMINAL MATTER DEDUCTED: Prioritize interacting strictly with police (FIR) or appropriate magistrates as per CrPC.")
        elif issue_type == 'Civil':
            insights.append("CIVIL MATTER DEDUCTED: Cases typically commence with formal legal notices followed by mediation or court filings under CPC.")
            
        if severity == 'High':
            insights.append("URGENT LEVEL [HIGH]: Immediate preventative or punitive legal mechanisms must be employed to prevent excessive harm or loss.")
        elif severity == 'Medium':
            insights.append("URGENT LEVEL [MEDIUM]: Proceed systematically through defined grievance redressal layers within standard timelines.")
        elif severity == 'Low':
            insights.append("URGENT LEVEL [LOW]: Strongly prefer out-of-court settlements, arbitration, or localized institutional mediation.")
            
        if not insights:
            insights.append("Consult a legal professional for exact applicability of the law to your situation.")
            
        return " | ".join(insights)
