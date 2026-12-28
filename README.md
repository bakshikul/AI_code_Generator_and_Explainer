# 🚀 AI Code Generator & Explainer

An AI-powered application that generates code in multiple programming languages from natural language prompts and explains the generated code in simple, understandable terms.

This project uses **LangChain, Hugging Face, TinyLlama, and Streamlit** to demonstrate how Large Language Models (LLMs) can be integrated into real-world applications.

## ✨ Features

- **Multi-Language Code Generation:** Generate code in Python, Java, C, C++, JavaScript, and other programming languages.
- **Code Explanation:** Get easy-to-understand explanations of generated code.
- **Natural Language Processing:** Convert simple English instructions into programming solutions.
- **Interactive Web Interface:** Clean and user-friendly interface built with Streamlit.
- **Local LLM Integration:** Uses TinyLlama 1.1B Chat Model through Hugging Face.
- **LangChain Pipelines:** Uses prompt templates, output parsers, and runnable chains.
- **Model Caching:** Uses Streamlit caching to avoid loading the model repeatedly.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM application development |
| Hugging Face | Model integration |
| TinyLlama 1.1B | Language model |
| Streamlit | Web application interface |
| PyTorch | Deep learning framework |

## 📂 Project Structure

```text
Ai_code_Generator_and_Explainer/
│
├── code_app.py
├── passthrough_runnable.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/bakshikul/Ai_code_Generator_and_Explainer.git
```

### 2. Navigate to the project directory

```bash
cd Ai_code_Generator_and_Explainer
```

### 3. Create a virtual environment

This project uses `uv` for Python environment management.

```bash
uv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
uv pip install -r requirements.txt
```

### 6. Run the Streamlit application

```bash
uv run streamlit run code_app.py
```

The application will open in your browser.

## 🧠 How It Works

The application follows an LLM-based code generation and explanation pipeline.

1. The user enters a programming problem in natural language.
2. LangChain's `ChatPromptTemplate` prepares the prompt.
3. TinyLlama generates code based on the user's instructions.
4. `StrOutputParser` processes the model response.
5. The generated code is passed to another prompt template.
6. TinyLlama generates a simple explanation of the code.
7. Streamlit displays the generated code and its explanation.

## 💡 Example

**Input Prompt:**

```text
Write a Java program to check whether a number is prime.
```

**Expected Output:**

- A generated Java program.
- A simple explanation describing how the code works.

You can request code in different programming languages simply by mentioning the desired language in your prompt.

## 📌 Project Files Explained

### 1. `code_app.py`

Implements the interactive Streamlit application. It uses LangChain and TinyLlama to generate code and explain it.

### 2. `passthrough_runnable.py`

Demonstrates LangChain's Runnable architecture, including:

- `RunnableParallel`
- `RunnablePassthrough`
- `ChatPromptTemplate`
- `StrOutputParser`

It creates a pipeline that generates code and processes it further to produce an explanation.

## 🔮 Future Improvements

- Code debugging and error detection.
- Code optimization and suggestions.
- Code conversion between programming languages.
- Download generated code.
- Support for additional and more powerful LLMs.
- Chat history and conversation management.

## 👨‍💻 Author

**Kul Bakshi**

GitHub: [@bakshikul](https://github.com/bakshikul)

## ⭐ Support

If you find this project interesting or useful, consider giving the repository a star!

**Repository:** [AI Code Generator & Explainer](https://github.com/bakshikul/Ai_code_Generator_and_Explainer)
