# AI Code Generator & Explainer 🚀

An AI-powered application that generates Python code from natural language prompts and explains the generated code in simple terms.

Built using **LangChain, Hugging Face, TinyLlama, and Streamlit**, this project demonstrates the practical implementation of Large Language Models (LLMs) with LangChain Runnable Chains.

## ✨ Features

- **AI Code Generation:** Generate Python code using natural language instructions.
- **Code Explanation:** Get simple explanations of generated code.
- **Interactive UI:** User-friendly interface built with Streamlit.
- **Local LLM:** Uses TinyLlama 1.1B Chat Model through Hugging Face.
- **LangChain Integration:** Uses prompt templates, output parsers, and runnable chains.
- **Efficient Model Loading:** Uses Streamlit caching to avoid repeatedly loading the model.

## 🛠️ Technologies Used

- Python
- LangChain
- LangChain Hugging Face
- Hugging Face Transformers
- TinyLlama 1.1B
- Streamlit
- PyTorch

## 📂 Project Structure

```text
code-generator-and-explainer/
│
├── code_app.py
├── passthrough_runnable.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/code-generator-and-explainer.git
```

### 2. Navigate to the project directory

```bash
cd code-generator-and-explainer
```

### 3. Create a virtual environment using uv

```bash
uv venv
```

Activate the environment:

**Windows:**
```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
uv pip install -r requirements.txt
```

### 5. Run the application

```bash
uv run streamlit run code_app.py
```

## 🧠 How It Works

1. The user enters a natural language prompt.
2. LangChain's ChatPromptTemplate prepares the input.
3. TinyLlama generates the requested Python code.
4. The generated response is processed using StrOutputParser.
5. The generated code is passed to another prompt template.
6. TinyLlama generates a simple explanation of the code.
7. Streamlit displays both the code and explanation.

## 📌 Example

**Input:**
```text
Write a Python program to check whether a number is palindrome.
```

**Output:**
- Generated Python code.
- Step-by-step explanation of the generated code.

## 🚀 Future Improvements

- Support for multiple programming languages.
- Code debugging and error detection.
- Code optimization suggestions.
- Download generated code as a Python file.
- Support for additional LLM models.
- Conversation history.

## 👨‍💻 Author
Kul Bakshi <br>
Developed as a hands-on project to explore Large Language Models, LangChain, Hugging Face, and AI-powered application development.

---

⭐ If you find this project useful, consider giving it a star!
