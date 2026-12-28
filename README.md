# AI Code Generator & Explainer 🚀

An AI-powered application that generates code in multiple programming languages from natural language prompts and provides simple explanations of the generated code.

Built using **Python, LangChain, Hugging Face, TinyLlama, and Streamlit**, this project demonstrates how Large Language Models (LLMs) can be integrated into an interactive application for code generation and explanation.

## ✨ Features

- **Multi-Language Code Generation:** Generate code in different programming languages such as Python, Java, C, C++, JavaScript, and more.
- **Code Explanation:** Get easy-to-understand explanations of generated code.
- **Natural Language Input:** Describe a programming problem in simple English.
- **Interactive Web Interface:** User-friendly interface developed with Streamlit.
- **LLM Integration:** Uses TinyLlama 1.1B Chat Model through Hugging Face.
- **LangChain Integration:** Implements prompt templates, output parsers, and runnable chains.
- **Model Caching:** Avoids repeatedly loading the model using Streamlit caching.

## 🛠️ Tech Stack

- Python
- LangChain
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

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/code-generator-and-explainer.git
```

### 2. Navigate to the project directory

```bash
cd code-generator-and-explainer
```

### 3. Create a virtual environment

```bash
uv venv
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

1. Enter a programming problem using natural language.
2. The LangChain prompt template processes the input.
3. TinyLlama generates code based on the given instructions.
4. The generated code is extracted and displayed.
5. The generated code is passed to another prompt template.
6. The LLM generates a simple explanation.
7. Both the code and its explanation are displayed through Streamlit.

## 💡 Example

**Input:**

```text
Write a Java program to check whether a number is prime.
```

**Output:**

- Generated Java code.
- Simple explanation of the generated code.

You can also request solutions in Python, C, C++, JavaScript, and other programming languages.

## 🔮 Future Improvements

- Code debugging and error detection.
- Code optimization suggestions.
- Support for additional LLM models.
- Download generated code.
- Code conversion between programming languages.
- Chat history and conversation support.

## 👨‍💻 Author
Kul Bakshi <br>
Developed as a hands-on project to explore Generative AI, Large Language Models, LangChain, and Hugging Face.

If you find this project useful, don't forget to ⭐ the repository!
