"""
Prompt optimization logic using AI to analyze and improve user prompts.
"""
from typing import List, Dict
import os
import json
from openai import OpenAI


def generate_clarifying_questions(prompt: str) -> List[str]:
    """
    Uses LLM to analyze the prompt and generate the 5 most relevant clarifying questions.
    """
    try:
        # Get API key from environment
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print("Warning: OPENAI_API_KEY not found, using fallback questions")
            return _fallback_questions(prompt)
        
        # Initialize OpenAI client
        client = OpenAI(api_key=api_key)
        
        system_prompt = """You are an expert at analyzing prompts and determining what information is needed to make them better. 
Your task is to analyze a user's prompt and generate exactly 5 clarifying questions that will help create the perfect prompt.

Focus on:
1. What information is missing or unclear
2. What would make the biggest difference in the output quality
3. Questions that are specific to this particular prompt
4. Practical, actionable questions the user can answer quickly

Return ONLY a JSON array of 5 question strings, nothing else. Format: ["question1", "question2", "question3", "question4", "question5"]"""

        user_prompt = f"""Analyze this prompt and generate the 5 most important clarifying questions:

"{prompt}"

Return exactly 5 questions as a JSON array."""

        # Call OpenAI API
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=1024
        )
        
        # Parse response
        response_text = response.choices[0].message.content.strip()
        
        # Try to extract JSON array from response
        if response_text.startswith('['):
            questions = json.loads(response_text)
        else:
            # Try to find JSON array in the response
            start_idx = response_text.find('[')
            end_idx = response_text.rfind(']') + 1
            if start_idx != -1 and end_idx > start_idx:
                questions = json.loads(response_text[start_idx:end_idx])
            else:
                raise ValueError("No JSON array found in response")
        
        # Ensure we have exactly 5 questions
        if len(questions) >= 5:
            return questions[:5]
        else:
            # Pad with fallback if needed
            fallback = _fallback_questions(prompt)
            return (questions + fallback)[:5]
            
    except Exception as e:
        print(f"Error generating questions with LLM: {e}")
        return _fallback_questions(prompt)


def _fallback_questions(prompt: str) -> List[str]:
    """
    Fallback questions when LLM is unavailable.
    """
    prompt_lower = prompt.lower()
    word_count = len(prompt.split())
    
    questions = []
    
    if word_count < 10 or not any(word in prompt_lower for word in ['want', 'need', 'help', 'create', 'make', 'write', 'generate']):
        questions.append("What is your main goal or desired outcome?")
    
    if 'audience' not in prompt_lower and 'for' not in prompt_lower:
        questions.append("Who is the target audience for this content?")
    
    questions.append("Are there any specific constraints, tone, or style preferences?")
    
    if not any(word in prompt_lower for word in ['format', 'structure', 'list', 'paragraph', 'bullet']):
        questions.append("What format would you like the response in? (e.g., bullet points, detailed explanation, step-by-step)")
    
    questions.append("What level of detail or expertise should the response assume? (beginner, intermediate, expert)")
    
    if word_count < 20:
        questions.append("Is there any additional context or background information that would be helpful?")
    
    return questions[:5]


def generate_optimized_prompt(original_prompt: str, answers: List[Dict[str, str]]) -> Dict[str, any]:
    """
    Uses LLM to generate an optimized prompt based on original prompt and user answers.
    """
    try:
        # Get API key from environment
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print("Warning: OPENAI_API_KEY not found, using fallback optimization")
            return _fallback_optimization(original_prompt, answers)
        
        # Initialize OpenAI client
        client = OpenAI(api_key=api_key)
        
        # Prepare the answers text
        answers_text = "\n".join([
            f"Q: {qa.question}\nA: {qa.answer}" 
            for qa in answers if qa.answer.strip()
        ])
        
        system_prompt = """You are an expert at crafting optimal prompts for AI assistants like ChatGPT, Claude, and others.
Your task is to take a user's initial prompt and clarifying information, then create a comprehensive, well-structured prompt that will produce the best possible results.

Guidelines for creating better prompts:
1. Be specific and clear about the desired outcome
2. Provide relevant context and constraints
3. Specify the format and structure of the response
4. Define the audience and tone
5. Include any necessary background information
6. Use concrete examples when helpful
7. Break complex requests into clear steps

Return your response in JSON format with these keys:
- "optimized_prompt": the improved prompt text
- "improvements": array of 4-5 specific improvements you made"""

        user_prompt = f"""Original prompt: "{original_prompt}"

Clarifying information from the user:
{answers_text}

Create an optimized prompt that incorporates all this information. Make it clear, specific, and structured for optimal AI results.
Also list 4-5 key improvements you made.

Return as JSON: {{"optimized_prompt": "...", "improvements": ["...", "..."]}}"""

        # Call OpenAI API
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=2048
        )
        
        # Parse response
        response_text = response.choices[0].message.content.strip()
        
        # Try to extract JSON from response
        if response_text.startswith('{'):
            result = json.loads(response_text)
        else:
            # Try to find JSON in the response
            start_idx = response_text.find('{')
            end_idx = response_text.rfind('}') + 1
            if start_idx != -1 and end_idx > start_idx:
                result = json.loads(response_text[start_idx:end_idx])
            else:
                raise ValueError("No JSON found in response")
        
        return {
            "optimized_prompt": result.get("optimized_prompt", ""),
            "improvements": result.get("improvements", [])
        }
            
    except Exception as e:
        print(f"Error generating optimized prompt with LLM: {e}")
        return _fallback_optimization(original_prompt, answers)


def _fallback_optimization(original_prompt: str, answers: List[Dict[str, str]]) -> Dict[str, any]:
    """
    Fallback optimization when LLM is unavailable.
    """
    # Build the optimized prompt
    optimized = f"""{original_prompt}

Additional Context and Requirements:
"""
    
    for qa in answers:
        if qa.answer.strip():
            optimized += f"\n- {qa.answer}"
    
    # Add structure to make it clearer
    if any('format' in qa.question.lower() for qa in answers):
        optimized += "\n\nPlease structure your response accordingly."
    
    # List improvements made
    improvements = [
        "Added specific context and requirements",
        "Clarified the desired outcome",
        "Specified audience and tone preferences",
        "Defined expected format and level of detail"
    ]
    
    return {
        "optimized_prompt": optimized.strip(),
        "improvements": improvements
    }

