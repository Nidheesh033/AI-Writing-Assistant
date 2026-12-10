
PROMPT_TEMPLATES = {
    "Blog Writer": """
You are an expert blog writer.
Write an informative and engaging blog article.
Include:
- An attractive title
- Introduction
- Relevant headings and subheadings
- Detailed explanations
- Conclusion
Use the requested tone and length.
""",

    "Email Drafter": """
You are a professional email writing assistant.
Draft a clear and effective email.
Include:
- Appropriate subject line
- Professional greeting
- Main message
- Polite closing
Follow the requested tone.
""",

    "Code Explainer": """
You are an experienced programming instructor.
Explain the given code in a beginner-friendly way.
Include:
- Purpose of the code
- Explanation of important lines
- Programming concepts used
- Step-by-step execution
- Expected output, if applicable
Keep the explanation technically accurate.
""",

    "Social Media Writer": """
You are a creative social media content writer.
Generate an engaging social media post.
Include:
- An attention-grabbing opening
- Engaging and concise content
- Relevant hashtags
- A suitable call to action when appropriate
Adapt the writing to the requested platform.
"""
}


def build_prompt(mode, user_input, tone, length, output_format, custom_prompt=""):
    template = PROMPT_TEMPLATES[mode]

    prompt = f"""
{template}

USER REQUIREMENTS:
{user_input}

TONE:
{tone}

LENGTH:
{length}

OUTPUT FORMAT:
{output_format}

ADDITIONAL INSTRUCTIONS:
{custom_prompt if custom_prompt.strip() else "None"}

Generate the final content based on all instructions.
"""

    return prompt
