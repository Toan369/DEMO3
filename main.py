#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def hello(name):
    """Greet a person by name"""
    return f"Xin chào {name}!"

def add(a, b):
    """Add two numbers"""
    return a + b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def main():
    """Main function"""
    print("=== Chương trình Python đơn giản ===")
    
    # Test greeting
    greeting = hello("Bạn")
    print(greeting)
    
    # Test addition
    result_add = add(5, 3)
    print(f"5 + 3 = {result_add}")
    
    # Test multiplication
    result_mult = multiply(4, 7)
    print(f"4 × 7 = {result_mult}")
    
    print("\n✓ Chương trình hoạt động bình thường!")

if __name__ == "__main__":
    main()
