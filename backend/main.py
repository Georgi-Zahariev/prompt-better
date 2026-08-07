from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env from project root (parent directory of backend)
env_path = Path(__file__).parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

app = FastAPI(title="Prompt Better API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PromptRequest(BaseModel):
    prompt: str


class QuestionAnswer(BaseModel):
    question: str
    answer: str


class AnswersRequest(BaseModel):
    original_prompt: str
    answers: List[QuestionAnswer]


class QuestionsResponse(BaseModel):
    questions: List[str]


class OptimizedPromptResponse(BaseModel):
    optimized_prompt: str
    improvements: List[str]


@app.get("/")
async def root():
    return {"message": "Prompt Better API is running"}


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.post("/api/analyze-prompt", response_model=QuestionsResponse)
async def analyze_prompt(request: PromptRequest):
    """
    Analyzes the initial prompt and generates clarifying questions.
    """
    from prompt_optimizer import generate_clarifying_questions
    
    try:
        questions = generate_clarifying_questions(request.prompt)
        return QuestionsResponse(questions=questions)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing prompt: {str(e)}")


@app.post("/api/optimize-prompt", response_model=OptimizedPromptResponse)
async def optimize_prompt(request: AnswersRequest):
    """
    Generates an optimized prompt based on the original prompt and user answers.
    """
    from prompt_optimizer import generate_optimized_prompt
    
    try:
        result = generate_optimized_prompt(
            request.original_prompt,
            request.answers
        )
        return OptimizedPromptResponse(
            optimized_prompt=result["optimized_prompt"],
            improvements=result["improvements"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error optimizing prompt: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
