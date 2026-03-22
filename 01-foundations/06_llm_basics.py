"""
LLM Basics - Working with OpenAI and Anthropic APIs

Learn the fundamentals of working with Large Language Models.
"""

import os
from typing import List, Dict
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Note: This file shows the patterns - you'll need to add API keys to use it


def openai_basic_example():
    """Basic OpenAI API usage."""
    print("\n" + "=" * 60)
    print("OpenAI API Basics")
    print("=" * 60)
    
    try:
        from openai import OpenAI
        
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
        # Simple completion
        print("\n1. Simple Completion")
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "What is an AI agent?"}
            ],
            temperature=0.7,
            max_tokens=200
        )
        
        print(f"Response: {response.choices[0].message.content}")
        print(f"Tokens used: {response.usage.total_tokens}")
        
        # Streaming response
        print("\n2. Streaming Response")
        stream = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Count from 1 to 5"}],
            stream=True
        )
        
        print("Streaming: ", end="", flush=True)
        for chunk in stream:
            if chunk.choices[0].delta.content:
                print(chunk.choices[0].delta.content, end="", flush=True)
        print("\n")
        
    except ImportError:
        print("OpenAI package not installed. Run: pip install openai")
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure OPENAI_API_KEY is set in .env file")


def anthropic_basic_example():
    """Basic Anthropic API usage."""
    print("\n" + "=" * 60)
    print("Anthropic API Basics")
    print("=" * 60)
    
    try:
        from anthropic import Anthropic
        
        client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        
        print("\n1. Simple Completion")
        response = client.messages.create(
            model="claude-3-sonnet-20240229",
            max_tokens=200,
            messages=[
                {"role": "user", "content": "What is an AI agent?"}
            ]
        )
        
        print(f"Response: {response.content[0].text}")
        print(f"Tokens used: {response.usage.input_tokens + response.usage.output_tokens}")
        
    except ImportError:
        print("Anthropic package not installed. Run: pip install anthropic")
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure ANTHROPIC_API_KEY is set in .env file")


def prompt_engineering_examples():
    """Demonstrate prompt engineering techniques."""
    print("\n" + "=" * 60)
    print("Prompt Engineering Patterns")
    print("=" * 60)
    
    # Pattern 1: Zero-shot
    zero_shot = """Classify the sentiment of this text: "I love this product!"
Output: Positive or Negative"""
    
    # Pattern 2: Few-shot
    few_shot = """Classify the sentiment of these texts:

Text: "This is amazing!"
Sentiment: Positive

Text: "I hate this."
Sentiment: Negative

Text: "This is okay."
Sentiment: Neutral

Text: "Best purchase ever!"
Sentiment:"""
    
    # Pattern 3: Chain of Thought
    chain_of_thought = """Question: If I have 3 apples and buy 2 more, then give 1 to my friend, how many do I have?

Let's think step by step:
1. Starting apples: 3
2. After buying more: 3 + 2 = 5
3. After giving to friend: 5 - 1 = 4

Answer: 4 apples"""
    
    # Pattern 4: System prompts
    system_prompts = {
        "helpful": "You are a helpful, respectful, and honest assistant.",
        "expert": "You are an expert Python programmer with 10 years of experience.",
        "concise": "You are a concise assistant who gives brief, to-the-point answers.",
        "creative": "You are a creative assistant who thinks outside the box.",
    }
    
    # Pattern 5: Structured output
    structured_output = """Extract the following information from the text:
Text: "John Smith, age 30, works as a software engineer in San Francisco."

Output format:
{
    "name": "...",
    "age": ...,
    "occupation": "...",
    "location": "..."
}"""
    
    print("\n1. Zero-shot Prompting:")
    print(zero_shot)
    
    print("\n2. Few-shot Prompting:")
    print(few_shot)
    
    print("\n3. Chain of Thought:")
    print(chain_of_thought)
    
    print("\n4. System Prompts:")
    for name, prompt in system_prompts.items():
        print(f"  {name}: {prompt}")
    
    print("\n5. Structured Output:")
    print(structured_output)


def parameter_examples():
    """Explain LLM parameters."""
    print("\n" + "=" * 60)
    print("Understanding LLM Parameters")
    print("=" * 60)
    
    parameters = {
        "temperature": {
            "range": "0.0 - 2.0",
            "default": "0.7",
            "description": "Controls randomness. 0 = deterministic, 2 = very random",
            "use_cases": {
                "0.0-0.3": "Factual answers, code generation, math",
                "0.7-0.9": "Creative writing, brainstorming",
                "1.0-2.0": "Highly creative, experimental"
            }
        },
        "max_tokens": {
            "range": "1 - model_max",
            "default": "varies",
            "description": "Maximum tokens in the response",
            "use_cases": {
                "50-200": "Short answers, summaries",
                "500-1000": "Medium explanations",
                "2000+": "Long-form content, articles"
            }
        },
        "top_p": {
            "range": "0.0 - 1.0",
            "default": "1.0",
            "description": "Nucleus sampling - consider tokens with top P probability mass",
            "use_cases": {
                "0.9": "Good balance of quality and diversity",
                "0.95": "Slightly more creative",
                "1.0": "Consider all tokens"
            }
        },
        "frequency_penalty": {
            "range": "-2.0 - 2.0",
            "default": "0.0",
            "description": "Reduce repetition based on token frequency",
            "use_cases": {
                "0.0": "No penalty",
                "0.5-1.0": "Reduce common repetitions",
                "1.0+": "Strongly avoid repetition"
            }
        },
        "presence_penalty": {
            "range": "-2.0 - 2.0",
            "default": "0.0",
            "description": "Encourage talking about new topics",
            "use_cases": {
                "0.0": "No penalty",
                "0.5-1.0": "Encourage topic diversity",
                "1.0+": "Strongly push for new topics"
            }
        }
    }
    
    for param, info in parameters.items():
        print(f"\n{param.upper()}")
        print(f"  Range: {info['range']}")
        print(f"  Default: {info['default']}")
        print(f"  Description: {info['description']}")
        print(f"  Use Cases:")
        for value, use_case in info['use_cases'].items():
            print(f"    {value}: {use_case}")


def token_management():
    """Explain token management."""
    print("\n" + "=" * 60)
    print("Token Management")
    print("=" * 60)
    
    print("""
What are tokens?
- Tokens are pieces of words used by LLMs
- 1 token ≈ 4 characters in English
- 1 token ≈ ¾ of a word
- "Hello world!" = ~3 tokens
- 100 tokens ≈ 75 words

Context Windows:
- GPT-3.5-turbo: 16K tokens
- GPT-4: 8K tokens (regular), 32K/128K (extended)
- Claude 3: 200K tokens
- Gemini 1.5 Pro: 1M tokens

Cost Implications:
- OpenAI GPT-4:
  * Input: $0.03 / 1K tokens
  * Output: $0.06 / 1K tokens
- Anthropic Claude 3:
  * Input: $0.015 / 1K tokens
  * Output: $0.075 / 1K tokens

Best Practices:
1. Track token usage in production
2. Implement token counting before API calls
3. Truncate or summarize long contexts
4. Use appropriate models for task complexity
5. Cache system prompts when possible
""")


def main():
    """Run all examples."""
    print("=" * 60)
    print("LLM Basics - Complete Guide")
    print("=" * 60)
    
    # Show parameter explanations
    parameter_examples()
    
    # Show token management
    token_management()
    
    # Show prompt patterns
    prompt_engineering_examples()
    
    # Try API examples (will only work if API keys are set)
    print("\n" + "=" * 60)
    print("API Examples (requires API keys)")
    print("=" * 60)
    
    if os.getenv("OPENAI_API_KEY"):
        openai_basic_example()
    else:
        print("\nOpenAI: Set OPENAI_API_KEY in .env to test")
    
    if os.getenv("ANTHROPIC_API_KEY"):
        anthropic_basic_example()
    else:
        print("\nAnthropic: Set ANTHROPIC_API_KEY in .env to test")
    
    print("\n" + "=" * 60)
    print("Key Takeaways:")
    print("1. Different models have different strengths")
    print("2. Temperature controls creativity vs. determinism")
    print("3. Prompt engineering is crucial for good results")
    print("4. Always track token usage for cost management")
    print("5. Use appropriate context windows for your task")
    print("=" * 60)


if __name__ == "__main__":
    main()
