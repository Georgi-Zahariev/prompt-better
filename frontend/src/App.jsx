import { useState } from 'react'
import axios from 'axios'
import './App.css'

const API_URL = 'http://localhost:8000/api'

function App() {
  const [step, setStep] = useState(1) // 1: Input, 2: Questions, 3: Result
  const [originalPrompt, setOriginalPrompt] = useState('')
  const [questions, setQuestions] = useState([])
  const [answers, setAnswers] = useState([])
  const [optimizedPrompt, setOptimizedPrompt] = useState('')
  const [improvements, setImprovements] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleAnalyzePrompt = async () => {
    if (!originalPrompt.trim()) {
      setError('Please enter a prompt first')
      return
    }

    setLoading(true)
    setError('')

    try {
      const response = await axios.post(`${API_URL}/analyze-prompt`, {
        prompt: originalPrompt
      })

      setQuestions(response.data.questions)
      setAnswers(response.data.questions.map(q => ({ question: q, answer: '' })))
      setStep(2)
    } catch (err) {
      setError('Failed to analyze prompt. Please try again.')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const handleAnswerChange = (index, value) => {
    const newAnswers = [...answers]
    newAnswers[index].answer = value
    setAnswers(newAnswers)
  }

  const handleGenerateOptimized = async () => {
    setLoading(true)
    setError('')

    try {
      const response = await axios.post(`${API_URL}/optimize-prompt`, {
        original_prompt: originalPrompt,
        answers: answers
      })

      setOptimizedPrompt(response.data.optimized_prompt)
      setImprovements(response.data.improvements)
      setStep(3)
    } catch (err) {
      setError('Failed to generate optimized prompt. Please try again.')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const handleCopyToClipboard = () => {
    navigator.clipboard.writeText(optimizedPrompt)
    alert('Copied to clipboard!')
  }

  const handleStartOver = () => {
    setStep(1)
    setOriginalPrompt('')
    setQuestions([])
    setAnswers([])
    setOptimizedPrompt('')
    setImprovements([])
    setError('')
  }

  return (
    <div className="app">
      <div className="container">
        <header className="header">
          <h1>Prompt Better</h1>
          <p>Transform your vague prompts into powerful AI instructions</p>
        </header>

        <div className="steps">
          <div className={`step ${step >= 1 ? 'active' : ''} ${step > 1 ? 'completed' : ''}`}>
            <div className="step-number">1</div>
            <div className="step-label">Enter Prompt</div>
          </div>
          <div className={`step ${step >= 2 ? 'active' : ''} ${step > 2 ? 'completed' : ''}`}>
            <div className="step-number">2</div>
            <div className="step-label">Answer Questions</div>
          </div>
          <div className={`step ${step >= 3 ? 'active' : ''}`}>
            <div className="step-number">3</div>
            <div className="step-label">Get Result</div>
          </div>
        </div>

        {error && <div className="error">{error}</div>}

        {step === 1 && (
          <div className="card">
            <h2>What do you want to ask the AI?</h2>
            <p style={{ color: 'var(--text-secondary)', marginBottom: '1.5rem' }}>
              Enter your initial prompt below. It can be vague or incomplete - we'll help make it better!
            </p>
            <div className="form-group">
              <label htmlFor="prompt">Your Prompt</label>
              <textarea
                id="prompt"
                rows="6"
                placeholder="Example: help me write something for my business..."
                value={originalPrompt}
                onChange={(e) => setOriginalPrompt(e.target.value)}
              />
            </div>
            <button 
              className="button" 
              onClick={handleAnalyzePrompt}
              disabled={loading}
            >
              {loading ? 'Analyzing...' : 'Continue →'}
            </button>
          </div>
        )}

        {step === 2 && (
          <div className="card">
            <h2>Help us understand better</h2>
            <p style={{ color: 'var(--text-secondary)', marginBottom: '1.5rem' }}>
              Please answer these questions to help us create the perfect prompt for you.
            </p>
            <ul className="questions-list">
              {questions.map((question, index) => (
                <li key={index} className="question-item">
                  <div className="question-text">{question}</div>
                  <input
                    type="text"
                    placeholder="Your answer..."
                    value={answers[index]?.answer || ''}
                    onChange={(e) => handleAnswerChange(index, e.target.value)}
                  />
                </li>
              ))}
            </ul>
            <div style={{ display: 'flex', gap: '1rem' }}>
              <button 
                className="button button-secondary" 
                onClick={() => setStep(1)}
              >
                ← Back
              </button>
              <button 
                className="button" 
                onClick={handleGenerateOptimized}
                disabled={loading}
              >
                {loading ? 'Generating...' : 'Generate Optimized Prompt →'}
              </button>
            </div>
          </div>
        )}

        {step === 3 && (
          <>
            <div className="card">
              <h2>Your Optimized Prompt</h2>
              <p style={{ color: 'var(--text-secondary)', marginBottom: '1.5rem' }}>
                Copy this prompt and use it with ChatGPT, Claude, Grok, or any other AI tool for better results!
              </p>
              <div className="optimized-prompt">
                {optimizedPrompt}
              </div>
              <button className="button copy-button" onClick={handleCopyToClipboard}>
                📋 Copy to Clipboard
              </button>
            </div>

            <div className="card">
              <h2>Improvements Made</h2>
              <ul className="improvements">
                {improvements.map((improvement, index) => (
                  <li key={index} className="improvement-item">
                    {improvement}
                  </li>
                ))}
              </ul>
              <button className="button button-secondary" onClick={handleStartOver}>
                ← Start Over
              </button>
            </div>
          </>
        )}

        {loading && (
          <div className="loading">
            <div className="spinner"></div>
            <p>Processing...</p>
          </div>
        )}
      </div>
    </div>
  )
}

export default App
