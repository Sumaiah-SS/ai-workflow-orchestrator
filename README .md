# AI-Powered Workflow Automation Platform

An n8n-inspired workflow orchestration platform built in Python with AI-powered node configuration and intelligent routing using Claude and Gemini APIs.

## 🎯 Features

- **Visual Workflow Builder**: Create complex automation workflows
- **AI-Powered Nodes**: 12+ reusable workflow components with LLM intelligence
- **Event-Driven Architecture**: Real-time triggers via webhooks
- **Intelligent Routing**: AI-based decision making (sub-second latency)
- **Microservices Ready**: Modular architecture for scalability

## 🔧 Available Workflow Nodes

1. **API Integrator** - Connect to REST APIs with AI-assisted configuration
2. **Data Transformer** - LLM-powered data manipulation and formatting
3. **Decision Maker** - Intelligent routing based on AI analysis
4. **Notification Handler** - Smart alert delivery across channels
5. **Database Connector** - Automated query generation and execution
6. **File Processor** - AI-driven file parsing and transformation
7. **Webhook Listener** - Real-time event triggers
8. **HTTP Request** - Configurable API calls with retry logic
9. **JSON Parser** - Schema validation and transformation
10. **Scheduler** - Time-based workflow execution
11. **Error Handler** - Intelligent error recovery
12. **Logger** - Structured logging with AI insights

## 🚀 Technologies

- Python 3.8+
- Anthropic Claude API
- Google Gemini API
- FastAPI (for webhook server)
- JSON Schema validation

## 📦 Installation

```bash
pip install -r requirements.txt
```

## 🔑 Setup

Create a `.env` file:
```
ANTHROPIC_API_KEY=your_claude_api_key
GOOGLE_API_KEY=your_gemini_api_key
```

## 💻 Usage

### Create a Simple Workflow

```python
from workflow_engine import WorkflowEngine, Workflow

# Initialize engine
engine = WorkflowEngine()

# Create workflow
workflow = Workflow("data-processing-pipeline")

# Add nodes
workflow.add_node("webhook", type="webhook_listener", port=8080)
workflow.add_node("transform", type="data_transformer", 
                 config={"ai_model": "claude"})
workflow.add_node("decide", type="decision_maker", 
                 config={"rules": "AI-powered"})
workflow.add_node("notify", type="notification_handler")

# Connect nodes
workflow.connect("webhook", "transform")
workflow.connect("transform", "decide")
workflow.connect("decide", "notify")

# Run workflow
engine.execute(workflow)
```

### Run from CLI

```bash
python workflow_engine.py --file my_workflow.json
```

## 🏗️ Architecture

```
┌─────────────────────────────────────────┐
│         Workflow Engine                 │
├─────────────────────────────────────────┤
│  ┌────────┐  ┌────────┐  ┌────────┐   │
│  │ Node 1 │→ │ Node 2 │→ │ Node 3 │   │
│  │(API)   │  │(AI     │  │(Notify)│   │
│  └────────┘  │Transform)│  └────────┘   │
│              └────────┘                  │
│                  ↓                       │
│         ┌─────────────────┐             │
│         │ AI Decision     │             │
│         │ Engine (Claude) │             │
│         └─────────────────┘             │
└─────────────────────────────────────────┘
```

## 📊 Performance

- **Sub-second latency** for AI-powered decisions
- **12+ workflow nodes** for comprehensive automation
- **Event-driven** real-time processing
- **Scalable** microservices architecture

## 📝 Example Workflow

```json
{
  "name": "customer-support-automation",
  "nodes": [
    {
      "id": "webhook",
      "type": "webhook_listener",
      "config": {"path": "/support-ticket"}
    },
    {
      "id": "analyze",
      "type": "ai_analyzer",
      "config": {"model": "claude", "task": "sentiment_analysis"}
    },
    {
      "id": "route",
      "type": "decision_maker",
      "config": {"routing": "priority_based"}
    },
    {
      "id": "notify",
      "type": "notification_handler",
      "config": {"channels": ["email", "slack"]}
    }
  ],
  "connections": [
    {"from": "webhook", "to": "analyze"},
    {"from": "analyze", "to": "route"},
    {"from": "route", "to": "notify"}
  ]
}
```

## 🤝 Contributing

This project demonstrates AI-powered workflow orchestration concepts inspired by n8n. Contributions welcome!

## 📄 License

MIT License
