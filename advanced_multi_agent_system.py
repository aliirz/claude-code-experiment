"""
Advanced Multi-Agent Claude Code System
Uses ClaudeSDKClient for real file operations and code execution.
"""

import asyncio
import json
import os
import time
from dataclasses import dataclass
from typing import Dict, List, Optional, Any
from enum import Enum
from claude_code_sdk import (
    ClaudeSDKClient,
    ClaudeCodeOptions,
    AssistantMessage,
    UserMessage,
    ResultMessage,
    TextBlock,
    ToolUseBlock,
    ToolResultBlock
)

class AgentType(Enum):
    COORDINATOR = "coordinator"
    FILE_MANAGER = "file_manager"
    CODE_EXECUTOR = "code_executor"
    ANALYST = "analyst"

@dataclass
class AgentTask:
    id: str
    description: str
    agent_type: AgentType
    status: str = "pending"
    result: Optional[Any] = None
    workspace: str = "./agent_workspace"

class AdvancedAgent:
    def __init__(self, agent_type: AgentType, tools: List[str], system_prompt: str):
        self.type = agent_type
        self.tools = tools
        self.system_prompt = system_prompt
        self.client = None
        self.workspace = "./agent_workspace"
        self.completed_tasks = []
        
    async def initialize(self):
        """Initialize the agent's Claude client with specific permissions"""
        options = ClaudeCodeOptions(
            allowed_tools=self.tools,
            system_prompt=self.system_prompt
        )
        
        self.client = ClaudeSDKClient(options=options)
        await self.client.connect()
        print(f"🤖 {self.type.value} agent initialized with tools: {', '.join(self.tools)}")
        
    async def cleanup(self):
        """Clean up the agent's client connection"""
        if self.client:
            await self.client.disconnect()
            
    async def execute_task(self, task: AgentTask) -> Dict[str, Any]:
        """Execute a task using the agent's capabilities"""
        print(f"\n🎯 {self.type.value} executing: {task.description}")
        
        if not self.client:
            await self.initialize()
            
        # Send the task to Claude
        await self.client.query(task.description)
        
        # Collect all messages and tool usage
        messages = []
        tools_used = []
        files_created = []
        
        async for msg in self.client.receive_response():
            messages.append(msg)
            
            if isinstance(msg, AssistantMessage):
                for block in msg.content:
                    if isinstance(block, TextBlock):
                        print(f"💬 {self.type.value}: {block.text[:100]}...")
                    elif isinstance(block, ToolUseBlock):
                        tools_used.append(block.name)
                        print(f"🔧 Using tool: {block.name}")
                        
                        # Track file operations
                        if block.name == "Write":
                            file_path = block.input.get("file_path", "")
                            if file_path:
                                files_created.append(file_path)
                                print(f"📝 Creating file: {file_path}")
                                
            elif isinstance(msg, UserMessage):
                # Tool results
                for block in msg.content:
                    if isinstance(block, ToolResultBlock):
                        print(f"✅ Tool result: {block.content[:50] if block.content else 'Success'}...")
                        
            elif isinstance(msg, ResultMessage):
                print(f"✅ Task completed by {self.type.value}")
                break
        
        task.status = "completed"
        task.result = {
            "messages": [str(msg) for msg in messages],
            "tools_used": tools_used,
            "files_created": files_created
        }
        
        self.completed_tasks.append(task)
        return task.result

class AdvancedMultiAgentSystem:
    def __init__(self):
        self.agents = {}
        self.workspace = os.path.join(os.getcwd(), "agent_workspace")
        self.task_counter = 0
        self._ensure_workspace()
        self._initialize_agents()
        
    def _ensure_workspace(self):
        """Create workspace directory"""
        os.makedirs(self.workspace, exist_ok=True)
        print(f"📁 Workspace: {self.workspace}")
        
    def _initialize_agents(self):
        """Initialize all agent types with their specific capabilities"""
        
        # File Manager Agent - Has access to file operations
        self.agents[AgentType.FILE_MANAGER] = AdvancedAgent(
            AgentType.FILE_MANAGER,
            ["Read", "Write", "Edit", "Glob", "LS"],
            f"""You are a File Manager Agent with full file system access.
Your workspace is: {self.workspace}

Capabilities:
- Create, read, write, and edit files
- Organize directory structures  
- Manage project files and folders
- Search for files and patterns

Always create files in the workspace directory unless specifically instructed otherwise.
When creating project structures, organize them logically with proper folder hierarchy."""
        )
        
        # Code Executor Agent - Can run code and commands
        self.agents[AgentType.CODE_EXECUTOR] = AdvancedAgent(
            AgentType.CODE_EXECUTOR,
            ["Bash", "Read", "Write", "LS"],
            f"""You are a Code Executor Agent responsible for running and testing code.
Your workspace is: {self.workspace}

Capabilities:
- Execute Python, JavaScript, and shell commands
- Run tests and validate functionality
- Install dependencies and manage environments
- Performance monitoring and debugging

Always execute code safely and explain what you're running."""
        )
        
        # Analyst Agent - Focuses on analysis and review
        self.agents[AgentType.ANALYST] = AdvancedAgent(
            AgentType.ANALYST,
            ["Read", "Glob", "Grep"],
            f"""You are an Analysis Agent specialized in code review and system analysis.
Your workspace is: {self.workspace}

Capabilities:
- Code quality assessment and review
- Security vulnerability analysis
- Performance optimization suggestions
- Documentation and reporting

Provide detailed, actionable insights and recommendations."""
        )
        
        # Coordinator Agent - Orchestrates tasks
        self.agents[AgentType.COORDINATOR] = AdvancedAgent(
            AgentType.COORDINATOR,
            ["Read", "LS"],
            f"""You are a Coordinator Agent responsible for task orchestration.
Your workspace is: {self.workspace}

Capabilities:
- Analyze complex tasks and break them down
- Plan project structures and workflows
- Coordinate between different components
- Provide project management guidance

Focus on high-level planning and organization."""
        )
    
    async def execute_workflow(self, description: str) -> Dict[str, Any]:
        """Execute a complex workflow using multiple agents"""
        print(f"\n🚀 Starting workflow: {description}")
        print("=" * 60)
        
        workflow_results = {}
        
        # Determine the workflow type and agent sequence
        if any(keyword in description.lower() for keyword in ["web", "next", "app", "frontend"]):
            workflow_results = await self._web_development_workflow(description)
        elif any(keyword in description.lower() for keyword in ["data", "analysis", "csv", "chart"]):
            workflow_results = await self._data_analysis_workflow(description)
        elif any(keyword in description.lower() for keyword in ["security", "audit", "vulnerability"]):
            workflow_results = await self._security_workflow(description)
        else:
            workflow_results = await self._general_workflow(description)
            
        return workflow_results
    
    async def _web_development_workflow(self, description: str) -> Dict[str, Any]:
        """Web development specific workflow"""
        print("🌐 Web Development Workflow")
        
        results = {}
        
        # 1. Coordinator plans the project
        task1 = AgentTask(
            id=f"task_{self.task_counter}",
            description=f"Plan a web development project: {description}. Create a detailed project structure plan.",
            agent_type=AgentType.COORDINATOR
        )
        self.task_counter += 1
        
        results["planning"] = await self.agents[AgentType.COORDINATOR].execute_task(task1)
        
        # 2. File Manager creates the project structure
        task2 = AgentTask(
            id=f"task_{self.task_counter}",
            description=f"Create the complete project structure for: {description}. "
                       f"Include all necessary files, folders, package.json, components, etc.",
            agent_type=AgentType.FILE_MANAGER
        )
        self.task_counter += 1
        
        results["file_creation"] = await self.agents[AgentType.FILE_MANAGER].execute_task(task2)
        
        # 3. Code Executor sets up and runs the project
        task3 = AgentTask(
            id=f"task_{self.task_counter}",
            description="Install dependencies and test the web application. Run any setup commands needed.",
            agent_type=AgentType.CODE_EXECUTOR
        )
        self.task_counter += 1
        
        results["execution"] = await self.agents[AgentType.CODE_EXECUTOR].execute_task(task3)
        
        # 4. Analyst reviews the project
        task4 = AgentTask(
            id=f"task_{self.task_counter}",
            description="Analyze the web project for code quality, security, and performance. Provide recommendations.",
            agent_type=AgentType.ANALYST
        )
        self.task_counter += 1
        
        results["analysis"] = await self.agents[AgentType.ANALYST].execute_task(task4)
        
        return results
    
    async def _data_analysis_workflow(self, description: str) -> Dict[str, Any]:
        """Data analysis specific workflow"""
        print("📊 Data Analysis Workflow")
        
        results = {}
        
        # 1. File Manager creates sample data and scripts
        task1 = AgentTask(
            id=f"task_{self.task_counter}",
            description=f"Create sample data and Python analysis scripts for: {description}",
            agent_type=AgentType.FILE_MANAGER
        )
        self.task_counter += 1
        
        results["data_setup"] = await self.agents[AgentType.FILE_MANAGER].execute_task(task1)
        
        # 2. Code Executor runs the analysis
        task2 = AgentTask(
            id=f"task_{self.task_counter}",
            description="Execute the data analysis scripts and generate visualizations.",
            agent_type=AgentType.CODE_EXECUTOR
        )
        self.task_counter += 1
        
        results["execution"] = await self.agents[AgentType.CODE_EXECUTOR].execute_task(task2)
        
        # 3. Analyst interprets results
        task3 = AgentTask(
            id=f"task_{self.task_counter}",
            description="Analyze the data analysis results and provide business insights.",
            agent_type=AgentType.ANALYST
        )
        self.task_counter += 1
        
        results["insights"] = await self.agents[AgentType.ANALYST].execute_task(task3)
        
        return results
    
    async def _security_workflow(self, description: str) -> Dict[str, Any]:
        """Security analysis workflow"""
        print("🔒 Security Analysis Workflow")
        
        results = {}
        
        # 1. File Manager creates sample vulnerable code
        task1 = AgentTask(
            id=f"task_{self.task_counter}",
            description="Create sample code files with common security vulnerabilities for educational analysis.",
            agent_type=AgentType.FILE_MANAGER
        )
        self.task_counter += 1
        
        results["setup"] = await self.agents[AgentType.FILE_MANAGER].execute_task(task1)
        
        # 2. Analyst performs security review
        task2 = AgentTask(
            id=f"task_{self.task_counter}",
            description="Perform comprehensive security analysis of the code files. Identify vulnerabilities and risks.",
            agent_type=AgentType.ANALYST
        )
        self.task_counter += 1
        
        results["analysis"] = await self.agents[AgentType.ANALYST].execute_task(task2)
        
        # 3. File Manager creates secure versions
        task3 = AgentTask(
            id=f"task_{self.task_counter}",
            description="Create secure versions of the vulnerable code with proper fixes implemented.",
            agent_type=AgentType.FILE_MANAGER
        )
        self.task_counter += 1
        
        results["remediation"] = await self.agents[AgentType.FILE_MANAGER].execute_task(task3)
        
        return results
    
    async def _general_workflow(self, description: str) -> Dict[str, Any]:
        """General purpose workflow"""
        print("🔧 General Workflow")
        
        results = {}
        
        # Route to the most appropriate agent based on keywords
        if any(word in description.lower() for word in ["create", "file", "write", "build"]):
            primary_agent = AgentType.FILE_MANAGER
        elif any(word in description.lower() for word in ["run", "execute", "test", "install"]):
            primary_agent = AgentType.CODE_EXECUTOR
        elif any(word in description.lower() for word in ["analyze", "review", "check", "audit"]):
            primary_agent = AgentType.ANALYST
        else:
            primary_agent = AgentType.COORDINATOR
            
        task = AgentTask(
            id=f"task_{self.task_counter}",
            description=description,
            agent_type=primary_agent
        )
        self.task_counter += 1
        
        results["primary"] = await self.agents[primary_agent].execute_task(task)
        return results
    
    async def cleanup_all_agents(self):
        """Clean up all agent connections"""
        for agent in self.agents.values():
            await agent.cleanup()
        print("🧹 All agents cleaned up")

async def demo_advanced_system():
    """Demonstrate the advanced multi-agent system"""
    system = AdvancedMultiAgentSystem()
    
    try:
        print("🎯 Advanced Multi-Agent System Demo")
        print("=" * 50)
        
        # Demo workflows
        workflows = [
            "Write a python fast api app that can be used to get latest company stock prices"
            ]
        
        for i, workflow in enumerate(workflows, 1):
            print(f"\n🎬 Demo {i}: {workflow}")
            result = await system.execute_workflow(workflow)
            
            print(f"\n📋 Workflow {i} Results:")
            for phase, phase_result in result.items():
                tools_used = phase_result.get("tools_used", [])
                files_created = phase_result.get("files_created", [])
                print(f"  {phase}: {len(tools_used)} tools used, {len(files_created)} files created")
            
            # Show created files
            if os.path.exists(system.workspace):
                files = os.listdir(system.workspace)
                print(f"  📁 Workspace now contains: {len(files)} items")
        
        # Interactive mode
        print("\n🎮 Interactive Mode (type 'quit' to exit)")
        while True:
            try:
                user_input = input("\n💬 Enter a task: ").strip()
                if user_input.lower() in ['quit', 'exit', 'q']:
                    break
                    
                if user_input:
                    result = await system.execute_workflow(user_input)
                    print(f"\n✅ Task completed! Check {system.workspace} for results.")
                    
            except KeyboardInterrupt:
                print("\n👋 Exiting...")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                
    finally:
        await system.cleanup_all_agents()

if __name__ == "__main__":
    asyncio.run(demo_advanced_system())