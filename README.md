# 🤖 AI Coding Agent - Gemini Edition

A functional AI coding agent built from scratch using Python and Google's Gemini Flash API. This project demonstrates how to create an intelligent agent capable of understanding, modifying, and executing code through an agentic loop powered by tool calling.

## 🎯 What This Project Does

Build your own functional AI coding agent from the ground up using Python and the free Gemini Flash API. This project provides a deep understanding of how powerful AI tools work by guiding you through the creation of an agentic loop powered by tool calling.

Your agent can:

- 📂 **Read and analyze files** in your codebase
- ✍️ **Write and modify code files** intelligently
- 🔄 **Execute Python code** and get feedback
- 🧠 **Make decisions** based on file system interactions
- 💬 **Respond to natural language** coding requests

## 🚀 Features

- **File System Operations**: List, read, and write files with intelligent path handling
- **Code Execution**: Run Python scripts and capture outputs/errors
- **Tool Calling**: Structured function calling with Google Gemini API
- **Agentic Loop**: Autonomous decision-making for coding tasks
- **Cross-Platform**: Works on Windows, macOS, and Linux
- **Extensible Architecture**: Easy to add new tools and capabilities

## 🛠️ Tech Stack

- **Python 3.13+**
- **Google Gemini API** (gemini-2.0-flash-001)
- **Function Calling** for structured AI interactions
- **Subprocess** for code execution
- **Environment Variables** for secure API key management

## 📁 Project Structure

```
aiagent-gemini/
├── main.py                 # Main agent entry point
├── config.py              # Configuration settings
├── functions/             # Agent tool functions
│   ├── get_files_info.py  # File system listing
│   ├── get_file_content.py # File reading
│   ├── write_file.py      # File writing
│   └── run_python.py      # Code execution
├── calculator/            # Example project for testing
├── tests.py              # Test cases
└── pyproject.toml         # Project dependencies
```

## 🔧 Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/ai-coding-agent-gemini.git
   cd ai-coding-agent-gemini/aiagent-gemini
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   # or using uv
   uv sync
   ```

3. **Set up environment variables**

   ```bash
   # Create .env file
   echo "GEMINI_API_KEY=your_gemini_api_key_here" > .env
   ```

4. **Get your Gemini API key**
   - Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
   - Create a new API key
   - Add it to your `.env` file

## 🎮 Usage

### Basic Usage

```bash
python main.py "List all Python files in the current directory"
```

### Verbose Mode

```bash
python main.py "Create a simple calculator function" --verbose
```

### Example Prompts

- `"Show me all the files in the calculator directory"`
- `"Read the contents of main.py"`
- `"Create a new Python file with a hello world function"`
- `"Run the tests.py file and show me the output"`
- `"Fix any syntax errors in the calculator.py file"`

## 🔧 Available Tools

The agent comes with these built-in tools:

| Tool               | Description                | Usage                   |
| ------------------ | -------------------------- | ----------------------- |
| `get_files_info`   | List files and directories | File system exploration |
| `get_file_content` | Read file contents         | Code analysis           |
| `write_file`       | Create/modify files        | Code generation         |
| `run_python`       | Execute Python scripts     | Testing and validation  |

## 🎯 How It Works

1. **Input Processing**: Takes natural language prompts via command line
2. **Planning**: Agent analyzes the request and creates a function call plan
3. **Tool Execution**: Calls appropriate tools based on the plan
4. **Feedback Loop**: Processes results and may make additional tool calls
5. **Response**: Provides intelligent responses based on tool outputs

## 🧪 Example Session

```bash
$ python main.py "Create a simple Python calculator and test it"

# Agent will:
# 1. Create calculator.py with basic functions
# 2. Create test_calculator.py with test cases
# 3. Run the tests to validate functionality
# 4. Report results and any fixes needed
```

## 🔒 Security Features

- **Path Validation**: Prevents directory traversal attacks
- **Sandboxed Execution**: Safe code execution with timeouts
- **File Type Validation**: Only allows specific file operations
- **Working Directory Restrictions**: Limits operations to project scope

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📚 Learning Resources

This project teaches you:

- **Agentic AI Architecture**: How to build autonomous AI systems
- **Tool Calling**: Structured function calling with LLMs
- **API Integration**: Working with Google's Gemini API
- **File System Operations**: Safe file handling in AI applications
- **Error Handling**: Robust error management in AI workflows

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🎓 Credits

Built as part of the "Guide to Agentic AI" tutorial series, demonstrating practical implementation of AI coding agents using Google's Gemini API.

## 🐛 Issues & Support

Found a bug or need help? Please [open an issue](https://github.com/yourusername/ai-coding-agent-gemini/issues) with:

- Your operating system
- Python version
- Error messages (if any)
- Steps to reproduce

---

⭐ **Star this repo** if you found it helpful for learning about AI agents!
