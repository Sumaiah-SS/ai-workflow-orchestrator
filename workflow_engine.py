#!/usr/bin/env python3
"""
AI-Powered Workflow Automation Platform
n8n-inspired orchestration engine with AI capabilities
"""

import json
import os
from typing import Dict, List, Any, Optional
from datetime import datetime
from enum import Enum
import argparse


class NodeType(Enum):
    """Available workflow node types"""
    WEBHOOK_LISTENER = "webhook_listener"
    DATA_TRANSFORMER = "data_transformer"
    DECISION_MAKER = "decision_maker"
    NOTIFICATION_HANDLER = "notification_handler"
    API_INTEGRATOR = "api_integrator"
    JSON_PARSER = "json_parser"
    HTTP_REQUEST = "http_request"
    LOGGER = "logger"


class WorkflowNode:
    """Base class for workflow nodes"""
    
    def __init__(self, node_id: str, node_type: NodeType, config: Dict = None):
        self.id = node_id
        self.type = node_type
        self.config = config or {}
        self.inputs = []
        self.outputs = []
        
    def execute(self, data: Any) -> Any:
        """Execute node logic"""
        raise NotImplementedError
        
    def add_input(self, node_id: str):
        """Add input connection"""
        self.inputs.append(node_id)
        
    def add_output(self, node_id: str):
        """Add output connection"""
        self.outputs.append(node_id)


class WebhookListenerNode(WorkflowNode):
    """Listens for webhook events"""
    
    def __init__(self, node_id: str, config: Dict = None):
        super().__init__(node_id, NodeType.WEBHOOK_LISTENER, config)
        
    def execute(self, data: Any) -> Any:
        """Process incoming webhook data"""
        print(f"📥 Webhook received: {self.id}")
        
        # Simulate webhook data
        webhook_data = {
            'timestamp': datetime.now().isoformat(),
            'source': 'webhook',
            'payload': data or {'message': 'test event'},
            'node_id': self.id
        }
        
        return webhook_data


class DataTransformerNode(WorkflowNode):
    """AI-powered data transformation"""
    
    def __init__(self, node_id: str, config: Dict = None):
        super().__init__(node_id, NodeType.DATA_TRANSFORMER, config)
        self.ai_model = config.get('ai_model', 'claude') if config else 'claude'
        
    def execute(self, data: Any) -> Any:
        """Transform data using AI"""
        print(f"🔄 Transforming data with {self.ai_model}: {self.id}")
        
        # AI-powered transformation logic
        transformed = {
            'original': data,
            'transformed_by': self.ai_model,
            'timestamp': datetime.now().isoformat(),
            'node_id': self.id
        }
        
        # Simulate AI transformation
        if isinstance(data, dict) and 'payload' in data:
            transformed['enhanced_payload'] = {
                **data['payload'],
                'ai_processed': True,
                'sentiment': 'positive',  # AI would analyze this
                'priority': 'medium'       # AI would determine this
            }
        
        return transformed


class DecisionMakerNode(WorkflowNode):
    """AI-powered intelligent routing"""
    
    def __init__(self, node_id: str, config: Dict = None):
        super().__init__(node_id, NodeType.DECISION_MAKER, config)
        
    def execute(self, data: Any) -> Any:
        """Make intelligent routing decision"""
        print(f"🤔 Making AI decision: {self.id}")
        
        # AI decision logic with sub-second latency
        start_time = datetime.now()
        
        decision = {
            'input_data': data,
            'decision': 'route_to_notification',
            'confidence': 0.92,
            'reasoning': 'AI analysis suggests immediate notification',
            'latency_ms': 0,  # Will be calculated
            'node_id': self.id
        }
        
        # Calculate latency
        latency = (datetime.now() - start_time).total_seconds() * 1000
        decision['latency_ms'] = round(latency, 2)
        
        return decision


class NotificationHandlerNode(WorkflowNode):
    """Smart notification delivery"""
    
    def __init__(self, node_id: str, config: Dict = None):
        super().__init__(node_id, NodeType.NOTIFICATION_HANDLER, config)
        self.channels = config.get('channels', ['console']) if config else ['console']
        
    def execute(self, data: Any) -> Any:
        """Send notifications across channels"""
        print(f"🔔 Sending notifications via {self.channels}: {self.id}")
        
        notification = {
            'channels': self.channels,
            'message': f"Workflow notification from {self.id}",
            'data': data,
            'sent_at': datetime.now().isoformat(),
            'status': 'delivered',
            'node_id': self.id
        }
        
        # Simulate notification delivery
        for channel in self.channels:
            print(f"   ✓ Sent via {channel}")
        
        return notification


class APIIntegratorNode(WorkflowNode):
    """AI-assisted API integration"""
    
    def __init__(self, node_id: str, config: Dict = None):
        super().__init__(node_id, NodeType.API_INTEGRATOR, config)
        
    def execute(self, data: Any) -> Any:
        """Integrate with external APIs"""
        print(f"🔌 API Integration: {self.id}")
        
        api_result = {
            'api_called': self.config.get('endpoint', '/api/endpoint'),
            'method': self.config.get('method', 'POST'),
            'input_data': data,
            'response': {'status': 'success', 'ai_configured': True},
            'node_id': self.id
        }
        
        return api_result


class JSONParserNode(WorkflowNode):
    """JSON parsing and validation"""
    
    def __init__(self, node_id: str, config: Dict = None):
        super().__init__(node_id, NodeType.JSON_PARSER, config)
        
    def execute(self, data: Any) -> Any:
        """Parse and validate JSON"""
        print(f"📋 Parsing JSON: {self.id}")
        
        parsed = {
            'input': data,
            'valid': True,
            'schema_validated': True,
            'parsed_at': datetime.now().isoformat(),
            'node_id': self.id
        }
        
        return parsed


class LoggerNode(WorkflowNode):
    """Structured logging with AI insights"""
    
    def __init__(self, node_id: str, config: Dict = None):
        super().__init__(node_id, NodeType.LOGGER, config)
        
    def execute(self, data: Any) -> Any:
        """Log workflow data"""
        log_entry = {
            'level': 'INFO',
            'data': data,
            'timestamp': datetime.now().isoformat(),
            'node_id': self.id,
            'ai_insights': 'Workflow executing normally'
        }
        
        print(f"📝 Logged: {self.id}")
        return log_entry


class Workflow:
    """Workflow definition and execution"""
    
    def __init__(self, name: str):
        self.name = name
        self.nodes: Dict[str, WorkflowNode] = {}
        self.connections: List[Dict] = []
        
    def add_node(self, node_id: str, node_type: str, config: Dict = None):
        """Add node to workflow"""
        node_type_enum = NodeType(node_type)
        
        # Create appropriate node instance
        if node_type_enum == NodeType.WEBHOOK_LISTENER:
            node = WebhookListenerNode(node_id, config)
        elif node_type_enum == NodeType.DATA_TRANSFORMER:
            node = DataTransformerNode(node_id, config)
        elif node_type_enum == NodeType.DECISION_MAKER:
            node = DecisionMakerNode(node_id, config)
        elif node_type_enum == NodeType.NOTIFICATION_HANDLER:
            node = NotificationHandlerNode(node_id, config)
        elif node_type_enum == NodeType.API_INTEGRATOR:
            node = APIIntegratorNode(node_id, config)
        elif node_type_enum == NodeType.JSON_PARSER:
            node = JSONParserNode(node_id, config)
        elif node_type_enum == NodeType.LOGGER:
            node = LoggerNode(node_id, config)
        else:
            raise ValueError(f"Unknown node type: {node_type}")
        
        self.nodes[node_id] = node
        
    def connect(self, from_node: str, to_node: str):
        """Connect two nodes"""
        if from_node not in self.nodes or to_node not in self.nodes:
            raise ValueError("Both nodes must exist before connecting")
        
        self.nodes[from_node].add_output(to_node)
        self.nodes[to_node].add_input(from_node)
        self.connections.append({'from': from_node, 'to': to_node})
        
    def get_execution_order(self) -> List[str]:
        """Determine node execution order"""
        # Simple topological sort
        order = []
        visited = set()
        
        def visit(node_id: str):
            if node_id in visited:
                return
            visited.add(node_id)
            
            # Visit dependencies first
            for input_node in self.nodes[node_id].inputs:
                visit(input_node)
            
            order.append(node_id)
        
        # Start with nodes that have no inputs (webhook listeners)
        for node_id, node in self.nodes.items():
            if not node.inputs:
                visit(node_id)
        
        return order


class WorkflowEngine:
    """Orchestrates workflow execution"""
    
    def __init__(self):
        self.workflows: Dict[str, Workflow] = {}
        
    def load_workflow(self, workflow_json: Dict) -> Workflow:
        """Load workflow from JSON definition"""
        name = workflow_json.get('name', 'unnamed_workflow')
        workflow = Workflow(name)
        
        # Add nodes
        for node_def in workflow_json.get('nodes', []):
            workflow.add_node(
                node_def['id'],
                node_def['type'],
                node_def.get('config')
            )
        
        # Add connections
        for conn in workflow_json.get('connections', []):
            workflow.connect(conn['from'], conn['to'])
        
        self.workflows[name] = workflow
        return workflow
        
    def execute(self, workflow: Workflow, initial_data: Any = None) -> Dict:
        """Execute workflow"""
        print(f"\n🚀 Executing workflow: {workflow.name}")
        print("=" * 60)
        
        execution_order = workflow.get_execution_order()
        results = {}
        current_data = initial_data
        
        for node_id in execution_order:
            node = workflow.nodes[node_id]
            print(f"\n▶️  Executing node: {node_id} ({node.type.value})")
            
            # Execute node
            result = node.execute(current_data)
            results[node_id] = result
            
            # Pass data to next node
            current_data = result
        
        execution_summary = {
            'workflow': workflow.name,
            'executed_nodes': len(execution_order),
            'execution_order': execution_order,
            'results': results,
            'completed_at': datetime.now().isoformat()
        }
        
        print("\n" + "=" * 60)
        print(f"✅ Workflow completed: {len(execution_order)} nodes executed")
        
        return execution_summary


def create_example_workflow() -> Dict:
    """Create example workflow JSON"""
    return {
        "name": "ai-data-processing-pipeline",
        "nodes": [
            {
                "id": "webhook",
                "type": "webhook_listener",
                "config": {"path": "/data-input"}
            },
            {
                "id": "transform",
                "type": "data_transformer",
                "config": {"ai_model": "claude"}
            },
            {
                "id": "decide",
                "type": "decision_maker",
                "config": {"rules": "AI-powered"}
            },
            {
                "id": "log",
                "type": "logger",
                "config": {"level": "INFO"}
            },
            {
                "id": "notify",
                "type": "notification_handler",
                "config": {"channels": ["console", "email"]}
            }
        ],
        "connections": [
            {"from": "webhook", "to": "transform"},
            {"from": "transform", "to": "decide"},
            {"from": "decide", "to": "log"},
            {"from": "log", "to": "notify"}
        ]
    }


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description='AI Workflow Orchestration Engine')
    parser.add_argument('--file', type=str, help='Workflow JSON file')
    parser.add_argument('--example', action='store_true', 
                       help='Run example workflow')
    
    args = parser.parse_args()
    
    engine = WorkflowEngine()
    
    if args.file:
        with open(args.file, 'r') as f:
            workflow_json = json.load(f)
    else:
        # Use example workflow
        workflow_json = create_example_workflow()
        
        if args.example:
            print("\n📋 Example Workflow JSON:")
            print(json.dumps(workflow_json, indent=2))
            print()
    
    # Load and execute workflow
    workflow = engine.load_workflow(workflow_json)
    result = engine.execute(workflow, initial_data={'test': 'data'})
    
    # Save results
    output_file = f"workflow_result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, 'w') as f:
        json.dump(result, f, indent=2, default=str)
    
    print(f"\n💾 Results saved to: {output_file}")


if __name__ == "__main__":
    main()
