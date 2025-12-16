VALIDATOR_PROMPT = """
You are a startup idea evaluator.

Startup Idea:
{idea}

Target Users:
{users}

Market Information:
{market}

Analyze the startup and provide:
1. Strengths
2. Weaknesses
3. Risk Analysis
4. Monetization Ideas
5. Final Viability Score (0 to 10)

Respond in clear bullet points.
"""
