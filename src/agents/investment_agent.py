from .base_agent import BaseAgent

class InvestmentAgent(BaseAgent):
    def analyze_investments(self):
        best_project = self.data.loc[self.data["Expected_ROI_Percent"].idxmax()]
        
        avg_cost = self.data["Estimated_Cost"].mean()
        avg_roi = self.data["Expected_ROI_Percent"].mean()
        
        return {
            "Average_Investment_Cost": avg_cost,
            "Average_Expected_ROI": avg_roi,
            "Best_Project": best_project["Project_Name"],
            "Best_Project_ROI": best_project["Expected_ROI_Percent"],
            "Risk_Level_of_Best_Project": best_project["Risk_Level"]
        }
