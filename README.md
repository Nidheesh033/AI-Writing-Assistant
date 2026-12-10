
# AI Writing Assistant ✍️

An AI-powered writing assistant developed using Python,
Streamlit and Large Language Model APIs.

## Project Overview

This application helps users generate different types of
written content using Generative AI.

## Features

- Blog Writing
- Professional Email Drafting
- Code Explanation
- Social Media Content Generation
- Gemini API Integration
- OpenAI API Integration
- Adjustable Temperature Control
- Custom Writing Tone
- Output Length Selection
- Multiple Output Formats
- Download Generated Content

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- OpenAI API
- Prompt Engineering
- Python-dotenv

## Project Structure

AI-Writing-Assistant/
- app.py
- ai_engine.py
- prompts.py
- requirements.txt
- .env
- .gitignore

## Installation

1. Clone the repository:

   git clone https://github.com/YOUR-USERNAME/AI-Writing-Assistant.git

2. Navigate into the project:

   cd AI-Writing-Assistant

3. Create a virtual environment:

   python -m venv venv

4. Activate the environment on Windows:

   .\venv\Scripts\Activate.ps1

5. Install dependencies:

   pip install -r requirements.txt

6. Create a .env file and add your API key:

   GEMINI_API_KEY=your_api_key
   GEMINI_MODEL=your_available_gemini_model

7. Run the application:

   streamlit run app.py

## Security

Never upload API keys or credentials.
The .env file is excluded using .gitignore.

## Project Purpose

This project was developed as part of a
Generative AI and LLM Development learning internship.
