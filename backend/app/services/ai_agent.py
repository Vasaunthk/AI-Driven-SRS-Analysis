import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class AIAgent:
    def __init__(self):
        # Assumes GEMINI_API_KEY is in the .env file or environment variables
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("WARNING: GEMINI_API_KEY not set. AI Agent will return mock responses.")
            self.model = None
        else:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel('gemini-2.5-flash')

    def generate_insights(self, 
                          added: int, 
                          deleted: int, 
                          modified: int, 
                          volatility: float,
                          risk_level: str, 
                          cost_increase: float, 
                          time_delay: int, 
                          affected_module: str) -> str:
        """
        Generates an actionable insight paragraph based on the extracted NLP and ML features.
        """
        prompt = f"""
        You are an expert Agile Scrum Master and AI assistant analyzing a Software Requirement Specification (SRS) update.
        Based on the latest automated analysis, here are the change metrics and impact predictions:
        
        - Added Requirements: {added}
        - Deleted Requirements: {deleted}
        - Modified Requirements: {modified}
        - System Volatility: {volatility}%
        - Predicted Risk Level: {risk_level}
        - Predicted Cost Increase: {cost_increase}%
        - Predicted Sprint Delay: {time_delay} days
        - Most Likely Affected Module: {affected_module}
        
        Write a concise, highly professional 2-3 sentence insight summarizing this impact and suggesting 1-2 actionable recommendations for the development team. 
        Focus strictly on Agile planning (e.g., task splitting, assigning more resources to the affected module, adjusting sprint scope). Do not include pleasantries.
        """

        if not self.model:
            # Fallback mock response if no API key is set
            return f"Mock AI Insight: {risk_level} risk due to {modified} modified requirements. Consider splitting tasks for the {affected_module} module to mitigate the {time_delay}-day delay."

        try:
            response = self.model.generate_content(
                "System: You are a senior Agile Analyst.\n\n" + prompt
            )
            return response.text.strip()
            
        except Exception as e:
            return f"Error communicating with AI provider: {str(e)}"

if __name__ == "__main__":
    agent = AIAgent()
    print(agent.generate_insights(
        added=5, deleted=2, modified=10, volatility=15.0,
        risk_level="High", cost_increase=18.5, time_delay=5, affected_module="Backend API"
    ))
