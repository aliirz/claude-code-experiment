# Advanced Multi-Agent Claude Code System

An experimental multi-agent system built with the Claude Code SDK that demonstrates the power of collaborative AI agents. This system can create almost anything - from web applications to data analysis pipelines, security tools to AI models. It's an awesome experiment in agent coordination and real-world software development!

## 🚀 What Makes This System Awesome

This isn't just another code generator - it's a **real multi-agent system** where specialized AI agents collaborate with actual file system access and code execution capabilities. Each agent has different tools and permissions, creating a true division of labor.

## 🤖 The Agent Team

### 📁 File Manager Agent
- **Tools**: Read, Write, Edit, Glob, LS
- **Superpower**: Full file system access - can create any project structure
- **Real Capabilities**: Creates actual files, organizes directories, manages projects

### ⚡ Code Executor Agent  
- **Tools**: Bash, Read, Write, LS
- **Superpower**: Can run any code or command
- **Real Capabilities**: Installs packages, executes scripts, runs servers, tests applications

### 🔍 Analysis Agent
- **Tools**: Read, Glob, Grep
- **Superpower**: Deep code analysis and insights
- **Real Capabilities**: Security audits, performance analysis, code quality reviews

### 🎯 Coordinator Agent
- **Tools**: Read, LS
- **Superpower**: High-level planning and orchestration
- **Real Capabilities**: Breaks down complex tasks, coordinates workflows

## 🎨 What Can It Build?

The system adapts to any request and intelligently routes tasks to the right agents:

### 🌐 Web Development
- **Request**: "Create a Next.js app with real-time crypto prices"
- **Workflow**: File Manager creates structure → Code Executor runs build → Analyst optimizes

### 📊 Data Analysis
- **Request**: "Build a Python data pipeline for sales analysis"
- **Workflow**: File Manager creates datasets → Code Executor runs analysis → Analyst provides insights

### 🔒 Security Tools
- **Request**: "Create a vulnerability scanner"
- **Workflow**: File Manager sets up code → Analyst identifies issues → File Manager patches vulnerabilities

### 🤖 AI/ML Projects
- **Request**: "Build a machine learning model for predictions"
- **Workflow**: File Manager creates project → Code Executor trains model → Analyst evaluates performance

### 🚀 And Literally Anything Else!
- API servers, CLI tools, automation scripts, games, documentation sites, and more!

## 📁 Project Structure

```
cc-agents-pg/
├── advanced_multi_agent_system.py  # ⭐ The main multi-agent system
├── nextjs_agent_system.py          # Specialized Next.js workflow example
├── claude-code-sdk-python/         # Claude SDK source (for reference)
├── pyproject.toml                  # Dependencies
└── agent_workspace/                # Where agents create magic ✨
```

## 🛠️ Installation & Setup

1. **Install dependencies:**
   ```bash
   poetry install
   ```

2. **Set up environment:**
   ```bash
   # Create .env file with your Claude API key
   echo "ANTHROPIC_API_KEY=your_api_key_here" > .env
   ```

3. **Verify installation:**
   ```bash
   python nextjs_agent_system.py
   ```

## 🎮 Running the System

### The Main Event - Advanced Multi-Agent System
```bash
python advanced_multi_agent_system.py
```

This runs the general-purpose system that can build ANYTHING! Just tell it what you want:
- "Create a FastAPI server for stock prices"
- "Build a web scraper for news articles"  
- "Create a CLI tool for file organization"
- "Build a real-time chat application"
- "Create a machine learning pipeline"
- The sky's the limit! 🚀

### Specialized Example - Next.js Workflow
```bash
python nextjs_agent_system.py
```

A specialized workflow showing how agents can work together for Next.js development.

## 🔧 The Secret Sauce - How It Works

### 1. Using ClaudeSDKClient for Real Power
```python
# Not just text generation - REAL file and command access!
async with ClaudeSDKClient(options=options) as client:
    await client.query(prompt)
    async for msg in client.receive_response():
        # Actually creates files, runs commands, etc.
```

### 2. Agent Specialization Through Tool Permissions
```python
# Each agent only gets the tools they need
AgentType.FILE_MANAGER: ["Read", "Write", "Edit", "Glob", "LS"]
AgentType.CODE_EXECUTOR: ["Bash", "Read", "Write", "LS"]
AgentType.ANALYST: ["Read", "Glob", "Grep"]
AgentType.COORDINATOR: ["Read", "LS"]
```

### 3. Intelligent Task Routing
```python
def _select_primary_agent(self, task_type: str, description: str):
    # Automatically picks the right agent for the job
    if "file" in description or "create" in description:
        return AgentType.FILE_MANAGER
    elif "run" in description or "execute" in description:
        return AgentType.CODE_EXECUTOR
    elif "analyze" in description or "review" in description:
        return AgentType.ANALYST
```

### 4. Real-Time Monitoring
```python
# Track everything agents do
for block in msg.content:
    if isinstance(block, ToolUseBlock):
        print(f"🔧 Using tool: {block.name}")
        if block.name == "Write":
            files_created.append(block.input.get("file_path"))
```

## 💡 Real Example - Building a FastAPI Server

```
🚀 Starting workflow: Create a Python FastAPI server for stock prices
============================================================

🎯 file_manager executing: Create a Python FastAPI server...
🤖 file_manager agent initialized with tools: Read, Write, Edit, Glob, LS
💬 file_manager: I'll create a FastAPI server for fetching stock prices...
🔧 Using tool: Write
📝 Creating file: ./agent_workspace/main.py
✅ Tool result: File created successfully
🔧 Using tool: Write  
📝 Creating file: ./agent_workspace/requirements.txt
✅ Tool result: File created successfully
🔧 Using tool: Write
📝 Creating file: ./agent_workspace/README.md
✅ Task completed by file_manager

🎯 code_executor executing: Run the FastAPI server...
🤖 code_executor agent initialized with tools: Bash, Read, Write, LS
💬 code_executor: Installing dependencies and starting the server...
🔧 Using tool: Bash
Command: pip install -r requirements.txt
✅ Tool result: Successfully installed fastapi uvicorn requests
🔧 Using tool: Bash
Command: uvicorn main:app --reload
✅ Task completed by code_executor

Files Created: 3 | Commands Run: 2 | Workspace: ./agent_workspace
```

## 🌟 Why This Is Awesome

### It Actually Works!
- **Real files are created** - Check `./agent_workspace` after running
- **Real code is executed** - Servers start, tests run, builds complete
- **Real collaboration** - Agents see and modify each other's work
- **Real intelligence** - Agents adapt to any task you throw at them

### True Multi-Agent Behavior
Unlike systems that just prompt different personas, this creates actual specialized agents:
- Different tool permissions create genuine specialization
- Shared workspace enables real collaboration
- Sequential execution allows building on previous work
- Message streaming provides complete visibility

### Endless Possibilities
The system has successfully created:
- Web applications (Next.js, React, Vue)
- API servers (FastAPI, Express, Flask)
- Data analysis pipelines
- Machine learning models
- CLI tools and automation scripts
- Security scanners
- Documentation sites
- And so much more!

## 🔬 The Experiment

This project explores fundamental questions:
- Can AI agents truly collaborate on complex tasks?
- How do tool permissions affect agent behavior?
- What emerges when agents have real-world capabilities?
- How far can we push multi-agent coordination?

The results are fascinating - agents develop their own patterns, find creative solutions, and genuinely work together to solve problems.

## 🎓 Learning from the Code

The codebase demonstrates:
- **Advanced Claude SDK usage** - Beyond simple queries
- **Async/await patterns** - Proper concurrent agent management
- **Tool permission systems** - Security through capability restriction
- **Message stream processing** - Real-time monitoring and control
- **Workflow orchestration** - Complex multi-phase operations

## ⚡ Quick Tips

1. **Start simple** - Try "Create a hello world Python script"
2. **Be specific** - The more detail, the better the result
3. **Watch the output** - See exactly what each agent does
4. **Check the workspace** - Real files are created there
5. **Experiment freely** - The system adapts to any request

## 🚨 Important Notes

- This system has **real power** - it creates actual files and runs actual code
- Always run in a **safe environment** - agents can execute commands
- Review generated code before using in production
- The Claude API costs apply - monitor your usage

## 🎯 Future Explorations

Where could this go next?
- **More agent types** - Designer, Tester, Documenter, Deployer
- **Agent communication** - Direct agent-to-agent messaging
- **Learning systems** - Agents that improve over time
- **Distributed execution** - Agents running on different machines
- **Plugin architecture** - Extensible tool systems

This is just the beginning of what's possible with multi-agent AI systems!