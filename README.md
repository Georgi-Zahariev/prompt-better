# Prompt Better 🚀

An intelligent full-stack AI application that transforms vague, unclear prompts into optimized, effective prompts for AI tools like ChatGPT, Claude, and Grok.

## 🎯 What It Does

Prompt Better helps non-technical users get better results from AI assistants by:
1. **Analyzing** their initial (often vague) prompt
2. **Asking** targeted clarifying questions
3. **Generating** an optimized, well-structured prompt that maximizes AI effectiveness

## 🛠️ Tech Stack

- **Frontend**: React 18 + Vite
- **Backend**: Python + FastAPI
- **Styling**: Custom CSS with modern dark theme
- **API Communication**: Axios

## 📋 Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn

## 🚀 Quick Start

### Easy Start (Recommended)

Run the entire application with one command:

```bash
chmod +x start.sh  # Make script executable (first time only)
./start.sh
```

This will:
- Create a virtual environment at the root level (shared for the whole app)
- Install all backend dependencies
- Install all frontend dependencies
- Start both servers automatically

The application will be available at:
- Frontend: `http://localhost:5173`
- Backend API: `http://localhost:8000`

### Setup API Keys (Required for LLM Features)

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Get your OpenAI API key from [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)

3. Edit `.env` and add your API key:
```
OPENAI_API_KEY=your_actual_key_here
```

**Note**: The app will still work without an API key, but will use fallback hardcoded questions instead of AI-generated ones.

### Manual Setup (Alternative)

If you prefer to set up components individually:

#### Backend Setup

1. Create virtual environment at root level:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install backend dependencies:
```bash
cd backend
pip install -r requirements.txt
```

3. Run the backend server:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

#### Frontend Setup

1. Open a new terminal and navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The application will be available at `http://localhost:5173`

## 📱 How to Use

1. **Enter Your Prompt**: Type in your initial prompt, no matter how vague or incomplete
2. **Answer Questions**: Respond to 3-5 targeted questions that help clarify your intent
3. **Get Optimized Prompt**: Receive a well-structured, effective prompt ready to use with any AI tool
4. **Copy & Use**: Copy the optimized prompt and paste it into ChatGPT, Claude, Grok, etc.

## 🎨 Features

- ✨ Clean, modern dark UI
- 📊 Step-by-step wizard interface
- 🤖 **AI-powered question generation** - LLM decides the 5 most relevant questions for each prompt
- 🎯 **AI-powered prompt optimization** - LLM creates the perfect prompt based on your answers
- 📋 One-click copy to clipboard
- 🔄 Real-time prompt optimization
- 💡 Improvement suggestions with specific details
- 📱 Responsive design
- 🔧 Fallback mode when API key is not available

## 🧪 API Endpoints

- `GET /` - Health check
- `POST /api/analyze-prompt` - Analyzes prompt and generates questions
- `POST /api/optimize-prompt` - Generates optimized prompt from answers

## 🔧 Development

### Backend Structure
```
backend/
├── main.py                 # FastAPI application
├── prompt_optimizer.py     # Core optimization logic
├── requirements.txt        # Python dependencies
└── .env.example           # Environment variables template
```

### Frontend Structure
```
frontend/
├── src/
│   ├── App.jsx           # Main React component
│   ├── App.css           # Styles
│   └── main.jsx          # Entry point
├── index.html            # HTML template
├── vite.config.js        # Vite configuration
└── package.json          # npm dependencies
```

## 🚀 Future Enhancements

- [x] AI-powered question generation using OpenAI GPT-4
- [x] AI-powered prompt optimization using LLM
- [x] Root-level virtual environment for entire application
- [ ] User accounts and prompt history
- [ ] Pre-built prompt templates
- [ ] Multi-language support
- [ ] Prompt analytics and effectiveness tracking
- [ ] Browser extension
- [ ] Mobile app
- [ ] Support for multiple LLM providers (Anthropic, Google, etc.)

## 📄 License

MIT License - See LICENSE file for details

## 🤝 Contributing

Contributions are welcome! Feel free to submit issues and pull requests.

---

Built with ❤️ to make AI more accessible to everyone
When using ChatGPT, Claude, Grok and any other AI tool out there, your prompts are crusial for the quality of you daily tasks. PromptBetter is here to help you maximize the quality of your daily tasks.
