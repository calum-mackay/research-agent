Research Assistant App

This project is a simple research assistant powered by LangChain and OpenAI. It has two parts:

Backend – FastAPI service exposing an agent endpoint.

Frontend – React app with an input form to query the backend.

🚀 Getting Started
1. Clone the repo
git clone <your-repo-url>
cd <your-project-folder>

2. Backend Setup (FastAPI)
Create and activate a virtual environment
# From inside the backend folder (e.g. agent-1)
python3 -m venv venv
source venv/bin/activate    # macOS/Linux
venv\Scripts\activate       # Windows

Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

Run the FastAPI server
uvicorn main:app --host 0.0.0.0 --port 8000 --reload


The backend will be available at:
👉 http://localhost:8000

👉 Docs: http://localhost:8000/docs

3. Frontend Setup (React)
Install dependencies
cd frontend-app
npm install

Run the development server
npm start


The frontend will be available at:
👉 http://localhost:3000

4. Using the App

Open the frontend at http://localhost:3000
.

Enter a query (e.g. "What is the capital of France?").

The frontend will call the FastAPI backend and display results.

5. Environment Variables

Create a .env file in the backend folder (agent-1/) with your API keys:

OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here

🛠 Notes

Run both backend and frontend in separate terminals.

Backend must be running before submitting queries from the frontend.