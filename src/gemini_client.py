import os
import google.generativeai as genai
import json

class GeminiClient:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY is not set")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-2.5-flash')

    def analyze_pr_diff(self, diff_text):
        """
        Analyzes the PR diff using Gemini and returns a structured review.
        """
        prompt = f"""
        You are an expert Senior Software Engineer and Code Reviewer.
        Your task is to analyze the following Pull Request (PR) diff and provide a code review.

        Focus on:
        1. **Major Issues**: Security vulnerabilities, potential crashes, severe performance bottlenecks, or logical errors.
        2. **Code Quality**: Readability, maintainability, and adherence to best practices.
        3. **Suggestions**: Constructive feedback on how to improve the code.

        Output your response VALID JSON format with the following structure:
        {{
            "summary": "Brief summary of changes",
            "major_issues_found": boolean,
            "comments": [
                {{
                    "file": "filename (infer from diff if possible)",
                    "line": line_number (infer approximate if possible),
                    "type": "issue" | "suggestion" | "praise",
                    "content": "The comment text"
                }}
            ],
            "slack_alert_needed": boolean,
            "slack_message": "A short, urgent message for Slack if major issues are found (otherwise null)"
        }}
        
        If the diff is empty or trivial, adjust the response accordingly.

        PR DIFF:
        {diff_text[:30000]}  # Truncate to avoid context limit issues if extremely large
        """

        try:
            response = self.model.generate_content(prompt, generation_config={"response_mime_type": "application/json"})
            cleaned_text = response.text.strip()
            if cleaned_text.startswith("```json"):
                cleaned_text = cleaned_text[7:]
            if cleaned_text.startswith("```"):
                cleaned_text = cleaned_text[3:]
            if cleaned_text.endswith("```"):
                cleaned_text = cleaned_text[:-3]
            
            return json.loads(cleaned_text.strip())
        except Exception as e:
            print(f"Error communicating with Gemini: {e}")
            return None
