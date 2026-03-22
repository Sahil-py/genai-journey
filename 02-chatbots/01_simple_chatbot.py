"""
Simple Chatbot - Building Your First Conversational AI

Learn to build a basic chatbot with conversation history.
"""

import os
from typing import List, Dict, Optional
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()


class SimpleChatbot:
    """A simple chatbot with conversation history."""
    
    def __init__(self, system_prompt: str = "You are a helpful assistant.", max_history: int = 10):
        """Initialize the chatbot."""
        self.system_prompt = system_prompt
        self.max_history = max_history
        self.conversation_history: List[Dict[str, str]] = []
        self.session_start = datetime.now()
        
    def add_message(self, role: str, content: str):
        """Add a message to conversation history."""
        self.conversation_history.append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        
        # Trim history if needed (keep recent messages)
        if len(self.conversation_history) > self.max_history:
            self.conversation_history = self.conversation_history[-self.max_history:]
    
    def get_messages_for_api(self) -> List[Dict[str, str]]:
        """Format messages for API call."""
        messages = [{"role": "system", "content": self.system_prompt}]
        messages.extend([
            {"role": msg["role"], "content": msg["content"]}
            for msg in self.conversation_history
        ])
        return messages
    
    def chat(self, user_message: str) -> str:
        """Send a message and get response."""
        # Add user message to history
        self.add_message("user", user_message)
        
        try:
            from openai import OpenAI
            client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            
            # Call OpenAI API
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=self.get_messages_for_api(),
                temperature=0.7,
                max_tokens=500
            )
            
            # Extract assistant response
            assistant_message = response.choices[0].message.content
            
            # Add to history
            self.add_message("assistant", assistant_message)
            
            return assistant_message
            
        except ImportError:
            return "Error: OpenAI package not installed. Run: pip install openai"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def clear_history(self):
        """Clear conversation history."""
        self.conversation_history = []
        self.session_start = datetime.now()
    
    def get_stats(self) -> Dict:
        """Get conversation statistics."""
        return {
            "messages": len(self.conversation_history),
            "session_duration": str(datetime.now() - self.session_start),
            "user_messages": sum(1 for msg in self.conversation_history if msg["role"] == "user"),
            "assistant_messages": sum(1 for msg in self.conversation_history if msg["role"] == "assistant"),
        }
    
    def print_history(self):
        """Print the conversation history."""
        print("\n" + "=" * 60)
        print("CONVERSATION HISTORY")
        print("=" * 60)
        for msg in self.conversation_history:
            role = msg["role"].upper()
            content = msg["content"]
            print(f"\n{role}: {content}")
        print("\n" + "=" * 60)


def demo_simple_chatbot():
    """Demonstrate the simple chatbot."""
    print("=" * 60)
    print("Simple Chatbot Demo")
    print("=" * 60)
    
    # Create chatbot
    chatbot = SimpleChatbot(
        system_prompt="You are a friendly AI assistant who loves helping people learn about AI.",
        max_history=5
    )
    
    # Simulate conversation
    questions = [
        "What is an AI agent?",
        "Can you give me an example?",
        "What tools do agents use?",
        "How do I build one?",
    ]
    
    print("\nStarting conversation...")
    for question in questions:
        print(f"\n👤 USER: {question}")
        response = chatbot.chat(question)
        print(f"🤖 BOT: {response}")
        print("-" * 60)
    
    # Show stats
    print("\nConversation Statistics:")
    stats = chatbot.get_stats()
    for key, value in stats.items():
        print(f"  {key}: {value}")
    
    # Show history
    chatbot.print_history()


class StreamingChatbot(SimpleChatbot):
    """Chatbot with streaming responses."""
    
    def chat_stream(self, user_message: str):
        """Send a message and stream response."""
        self.add_message("user", user_message)
        
        try:
            from openai import OpenAI
            client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            
            stream = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=self.get_messages_for_api(),
                temperature=0.7,
                max_tokens=500,
                stream=True
            )
            
            full_response = ""
            print("🤖 BOT: ", end="", flush=True)
            
            for chunk in stream:
                if chunk.choices[0].delta.content:
                    content = chunk.choices[0].delta.content
                    print(content, end="", flush=True)
                    full_response += content
            
            print()  # New line after streaming
            
            # Add to history
            self.add_message("assistant", full_response)
            
            return full_response
            
        except Exception as e:
            return f"Error: {str(e)}"


def demo_streaming_chatbot():
    """Demonstrate streaming chatbot."""
    print("\n\n" + "=" * 60)
    print("Streaming Chatbot Demo")
    print("=" * 60)
    
    chatbot = StreamingChatbot(
        system_prompt="You are a concise assistant."
    )
    
    print("\n👤 USER: Explain AI agents in one sentence")
    chatbot.chat_stream("Explain AI agents in one sentence")


def interactive_chat():
    """Interactive chat session."""
    print("\n\n" + "=" * 60)
    print("Interactive Chat (type 'quit' to exit)")
    print("=" * 60)
    
    chatbot = SimpleChatbot(
        system_prompt="You are a helpful coding assistant."
    )
    
    print("\nChatbot ready! Start chatting...")
    print("(This demo requires OpenAI API key to be set)\n")
    
    while True:
        user_input = input("👤 YOU: ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'bye']:
            print("\n👋 Goodbye!")
            break
        
        if not user_input:
            continue
        
        if user_input == '/history':
            chatbot.print_history()
            continue
        
        if user_input == '/stats':
            stats = chatbot.get_stats()
            print("\nStats:", stats)
            continue
        
        if user_input == '/clear':
            chatbot.clear_history()
            print("\n✓ History cleared!")
            continue
        
        response = chatbot.chat(user_input)
        print(f"🤖 BOT: {response}\n")


def main():
    """Run all demos."""
    # Check if API key is set
    if not os.getenv("OPENAI_API_KEY"):
        print("=" * 60)
        print("⚠️  OpenAI API Key Not Found")
        print("=" * 60)
        print("\nTo run this demo:")
        print("1. Copy .env.example to .env")
        print("2. Add your OpenAI API key to .env")
        print("3. Run this script again")
        print("\nShowing chatbot structure without API calls...\n")
        
        # Show structure without API
        chatbot = SimpleChatbot()
        print("Chatbot initialized with:")
        print(f"  - System prompt: {chatbot.system_prompt}")
        print(f"  - Max history: {chatbot.max_history}")
        print(f"  - Messages: {len(chatbot.conversation_history)}")
        return
    
    # Run demos
    demo_simple_chatbot()
    demo_streaming_chatbot()
    
    # Ask if user wants interactive mode
    print("\n" + "=" * 60)
    choice = input("Try interactive chat? (y/n): ").strip().lower()
    if choice == 'y':
        interactive_chat()
    
    print("\n" + "=" * 60)
    print("Key Takeaways:")
    print("1. Maintain conversation history for context")
    print("2. Limit history to manage token usage")
    print("3. System prompts shape bot personality")
    print("4. Streaming improves user experience")
    print("5. Track stats for monitoring")
    print("=" * 60)


if __name__ == "__main__":
    main()
