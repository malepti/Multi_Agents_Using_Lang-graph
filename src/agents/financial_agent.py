from .base_agent import BaseAgent

class FinancialAgent(BaseAgent):
    def analyze_financials(self):
        self.data["Profit_Margin"] = (self.data["Profit"] / self.data["Revenue"]) * 100
        
        avg_cost = self.data["Production_Cost"].mean()
        avg_profit_margin = self.data["Profit_Margin"].mean()
        
        return {
            "Average_Production_Cost": avg_cost,
            "Average_Profit_Margin": avg_profit_margin,
            "Total_Revenue": self.data["Revenue"].sum(),
            "Total_Profit": self.data["Profit"].sum()
        }
