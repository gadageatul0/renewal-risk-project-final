import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def get_client():
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OPENAI_API_KEY not set. Please set it before running.")

    return OpenAI(api_key=api_key)

def generate_insights(customer_data):
    try:
        client = get_client()

        prompt = f"""
        You are a Customer Success Manager.

        Analyze this customer data:
        {customer_data}

        Provide:
        1. Risk reason
        2. Business impact
        3. Recommended actions
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error generating insights: {str(e)}"