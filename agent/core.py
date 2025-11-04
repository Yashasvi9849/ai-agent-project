"""
Core agent implementation with ReAct pattern
"""
import json
from openai import OpenAI
import config
from agent.prompts import SYSTEM_PROMPT
from tools.web_search import web_search, WEB_SEARCH_TOOL
from tools.web_fetch import web_fetch, WEB_FETCH_TOOL

class Agent:
    """
    Main agent class that implements ReAct (Reason + Act) pattern
    """
    
    def __init__(self):
        """Initialize the agent with OpenAI client and tools"""
        self.client = OpenAI(api_key=config.OPENAI_API_KEY)
        self.tools = [WEB_SEARCH_TOOL, WEB_FETCH_TOOL]
        self.conversation_history = []
        
        # Add system prompt to conversation
        self.conversation_history.append({
            "role": "system",
            "content": SYSTEM_PROMPT
        })
    
    def chat(self, user_message):
        """
        Main method to chat with the agent
        
        Args:
            user_message: User's input text
            
        Returns:
            Agent's response text
        """
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        # Run the ReAct loop
        response = self._react_loop()
        
        # Add assistant response to history
        self.conversation_history.append({
            "role": "assistant",
            "content": response
        })
        
        return response
    
    def _react_loop(self):
        """
        ReAct Loop: Reason → Act → Observe
        
        This is where the magic happens:
        1. Send conversation to OpenAI
        2. OpenAI decides: answer OR use tool
        3. If tool needed: execute it, send results back, repeat
        4. If no tool needed: return answer
        """
        iteration = 0
        
        while iteration < config.MAX_ITERATIONS:
            iteration += 1
            
            print(f"\n[Iteration {iteration}]")
            
            # Call OpenAI API
            response = self.client.chat.completions.create(
                model=config.MODEL,
                messages=self.conversation_history,
                tools=self.tools,
                temperature=config.TEMPERATURE
            )
            
            message = response.choices[0].message
            
            # Check if OpenAI wants to use a tool
            if message.tool_calls:
                print(f"🔧 Agent wants to use tool")
                
                # Add assistant's tool request to history
                self.conversation_history.append({
                    "role": "assistant",
                    "content": message.content or "",
                    "tool_calls": [
                        {
                            "id": tc.id,
                            "type": tc.type,
                            "function": {
                                "name": tc.function.name,
                                "arguments": tc.function.arguments
                            }
                        } for tc in message.tool_calls
                    ]
                })
                
                # Execute each tool call
                for tool_call in message.tool_calls:
                    tool_name = tool_call.function.name
                    tool_args = json.loads(tool_call.function.arguments)
                    
                    print(f"   Tool: {tool_name}")
                    print(f"   Args: {tool_args}")
                    
                    # Execute the tool
                    # Execute the tool
                    if tool_name == "web_search":
                        result = web_search(**tool_args)
                    elif tool_name == "web_fetch":
                         result = web_fetch(**tool_args)
                    else:
                        result = {"error": f"Unknown tool: {tool_name}"}
                    
                    print(f"   ✓ Got {len(result)} results")
                    
                    # Add tool result to history
                    self.conversation_history.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": json.dumps(result)
                    })
                
                # Continue loop - send tool results back to OpenAI
                continue
            
            else:
                # No tool needed - return final answer
                print("✅ Agent has final answer")
                return message.content or "I couldn't generate a response."
        
        # Max iterations reached
        return "I've reached my maximum steps. Please try rephrasing your question."
