from .base_agent import BaseAgent

class ManufacturingAgent(BaseAgent):
    def analyze_production(self):
        avg_speed = self.data["Production_Speed_CarsPerHour"].mean()
        failure_rate = (self.data["Failure"].sum() / len(self.data)) * 100
        avg_temp = self.data["Temperature_C"].mean()
        avg_vibration = self.data["Vibration_Level"].mean()

        return {
            "Average_Production_Speed": avg_speed,
            "Failure_Rate_Percent": failure_rate,
            "Average_Temperature": avg_temp,
            "Average_Vibration": avg_vibration
        }
