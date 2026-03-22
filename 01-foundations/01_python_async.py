"""
Python Async Basics for AI Applications

Learn how to use async/await for efficient API calls to LLMs.
This is crucial for building responsive AI applications.
"""

import asyncio
import time
from typing import List


# Example 1: Basic async function
async def fetch_data(url: str, delay: float = 1.0) -> str:
    """Simulate an API call with async sleep."""
    print(f"Starting fetch from {url}")
    await asyncio.sleep(delay)  # Simulate network delay
    print(f"Completed fetch from {url}")
    return f"Data from {url}"


# Example 2: Sequential vs Concurrent execution
async def sequential_example():
    """Sequential execution - slow!"""
    print("\n=== Sequential Execution ===")
    start = time.time()
    
    result1 = await fetch_data("api1", 1.0)
    result2 = await fetch_data("api2", 1.0)
    result3 = await fetch_data("api3", 1.0)
    
    elapsed = time.time() - start
    print(f"Sequential completed in {elapsed:.2f} seconds")
    return [result1, result2, result3]


async def concurrent_example():
    """Concurrent execution - fast!"""
    print("\n=== Concurrent Execution ===")
    start = time.time()
    
    # Run all three fetches concurrently
    results = await asyncio.gather(
        fetch_data("api1", 1.0),
        fetch_data("api2", 1.0),
        fetch_data("api3", 1.0),
    )
    
    elapsed = time.time() - start
    print(f"Concurrent completed in {elapsed:.2f} seconds")
    return results


# Example 3: Real-world pattern - calling multiple LLMs
async def call_llm(model: str, prompt: str) -> str:
    """Simulate calling an LLM API."""
    await asyncio.sleep(0.5)  # Simulate API latency
    return f"{model}: Response to '{prompt}'"


async def multi_model_comparison(prompt: str, models: List[str]):
    """Call multiple LLM models concurrently and compare responses."""
    print(f"\n=== Multi-Model Comparison ===")
    print(f"Prompt: {prompt}")
    
    start = time.time()
    
    # Call all models concurrently
    tasks = [call_llm(model, prompt) for model in models]
    responses = await asyncio.gather(*tasks)
    
    elapsed = time.time() - start
    
    print(f"\nResponses received in {elapsed:.2f} seconds:")
    for response in responses:
        print(f"  - {response}")
    
    return responses


# Example 4: Error handling in async
async def fetch_with_error_handling(url: str):
    """Demonstrate error handling in async functions."""
    try:
        await asyncio.sleep(0.5)
        if "error" in url:
            raise ValueError(f"Error fetching from {url}")
        return f"Success: {url}"
    except ValueError as e:
        print(f"Caught error: {e}")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None


async def error_handling_example():
    """Handle errors in concurrent operations."""
    print("\n=== Error Handling Example ===")
    
    results = await asyncio.gather(
        fetch_with_error_handling("api1"),
        fetch_with_error_handling("api_error"),
        fetch_with_error_handling("api3"),
        return_exceptions=True  # Don't stop on first error
    )
    
    print(f"Results: {results}")
    return results


# Example 5: Timeout handling
async def fetch_with_timeout(url: str, timeout: float = 2.0):
    """Fetch data with a timeout."""
    try:
        result = await asyncio.wait_for(
            fetch_data(url, delay=1.5),
            timeout=timeout
        )
        return result
    except asyncio.TimeoutError:
        print(f"Timeout fetching from {url}")
        return None


async def timeout_example():
    """Demonstrate timeout handling."""
    print("\n=== Timeout Example ===")
    
    result = await fetch_with_timeout("slow_api", timeout=1.0)
    print(f"Result: {result}")


# Main execution
async def main():
    """Run all examples."""
    # Sequential vs Concurrent
    await sequential_example()
    await concurrent_example()
    
    # Multi-model comparison
    models = ["gpt-4", "claude-3", "gemini-pro"]
    await multi_model_comparison("What is the capital of France?", models)
    
    # Error handling
    await error_handling_example()
    
    # Timeout
    await timeout_example()


if __name__ == "__main__":
    print("=" * 60)
    print("Python Async Basics for AI Applications")
    print("=" * 60)
    
    # Run the main async function
    asyncio.run(main())
    
    print("\n" + "=" * 60)
    print("Key Takeaways:")
    print("1. Use async/await for I/O-bound operations (API calls)")
    print("2. asyncio.gather() runs multiple async tasks concurrently")
    print("3. Always handle errors in async operations")
    print("4. Use timeouts to prevent hanging operations")
    print("5. Concurrent execution can be 3-10x faster for multiple API calls")
    print("=" * 60)
