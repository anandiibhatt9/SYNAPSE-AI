\# 🤖 SYNAPSE AI – Multi-Model Intelligence Platform



SYNAPSE AI is an AI-powered platform designed to generate intelligent responses using Generative AI models through a simple and interactive Streamlit interface.



The project aims to create a unified environment where users can interact with AI models and obtain useful, synthesized responses.



\## 🎯 Problem Statement



Different AI models can generate different answers to the same question. Users often need to switch between platforms to compare responses.



SYNAPSE AI aims to simplify this experience by providing a unified interface for AI-powered question answering and response synthesis.



\## ✨ Current Features



\- Interactive Streamlit-based interface.

\- AI-powered question answering using Google Gemini.

\- Synthesized responses through the SYNAPSE response generation module.

\- Modular backend architecture.

\- Environment variable-based API key management.

\- Error handling for API-related issues.



\## 🛠️ Technology Stack



\- Python

\- Streamlit

\- Google Gemini API

\- OpenAI API integration module

\- SQLite

\- Pandas

\- Python-dotenv



\## 📁 Project Structure



```text

SYNAPSE-AI/

│

├── app.py

│

├── backend/

│   ├── gemini.py

│   ├── openai\_client.py

│   ├── claude.py

│   ├── consensus.py

│   └── error\_handler.py

│

├── database/

│   └── db.py

│

├── utils/

│   └── helpers.py

│

├── .gitignore

├── requirements.txt

└── README.md

```



\## ⚙️ Installation and Setup



\### 1. Clone the repository



```bash

git clone https://github.com/aanandiibhatt9/SYNAPSE-AI.git

```



\### 2. Navigate to the project directory



```bash

cd SYNAPSE-AI

```



\### 3. Create a virtual environment



```bash

python -m venv venv

```



\### 4. Activate the virtual environment



Windows:



```bash

venv\\Scripts\\activate

```



\### 5. Install dependencies



```bash

pip install -r requirements.txt

```



\### 6. Configure environment variables



Create a `.env` file in the root directory.



Add your Gemini API key:



```env

GEMINI\_API\_KEY=your\_gemini\_api\_key

```



Never upload your `.env` file or expose your API keys publicly.



\### 7. Run the application



```bash

python -m streamlit run app.py

```



\## 🚀 Future Enhancements



\- Integration of multiple Generative AI models.

\- Parallel AI response generation.

\- Intelligent consensus and response comparison.

\- Chat history and persistent storage.

\- Improved interactive dashboard.

\- Cloud deployment.



\## 👩‍💻 Developer



Developed as an AI/ML project to explore Generative AI, API integration, modular backend development, and interactive application development.



\*\*Project:\*\* SYNAPSE AI  

\*\*Category:\*\* Artificial Intelligence / Generative AI

