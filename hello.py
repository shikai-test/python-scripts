#!/usr/bin/env python3
"""A simple hello world script."""

def greet(name: str) -> str:
    return f"Hello, {name}! Welcome to Python."

if __name__ == "__main__":
    print(greet("World"))
