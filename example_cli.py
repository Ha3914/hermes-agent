#!/usr/bin/env python3
"""
Example CLI tool demonstrating argparse usage, help documentation, and output formatting.

Usage:
    example_cli [OPTIONS] COMMAND [ARGS]

Commands:
    greet       Greet a user
    calculate   Perform calculations
    list        List items

Options:
    --verbose, -v  Enable verbose output
    --help, -h     Show this help message and exit
"""

import argparse
import sys


def format_output(message, is_verbose=False, is_error=False):
    """
    Format output messages with appropriate styling.
    """
    prefix = "[ERROR] " if is_error else ""  
    if is_verbose:
        prefix = "[VERBOSE] " + prefix
    print(f"{prefix}{message}")


def cmd_greet(args):
    """
    Handle the greet command.
    """
    name = args.name
    greeting = f"Hello, {name}!"
    if args.formal:
        greeting = f"Greetings, {name}."
    if args.verbose:
        format_output(f"Preparing to greet {name}...")
    format_output(greeting)


def cmd_calculate(args):
    """
    Handle the calculate command.
    """
    a = args.a
    b = args.b
    operation = args.operation
    
    if args.verbose:
        format_output(f"Calculating {a} {operation} {b}...")
    
    try:
        if operation == "add":
            result = a + b
        elif operation == "subtract":
            result = a - b
        elif operation == "multiply":
            result = a * b
        elif operation == "divide":
            if b == 0:
                format_output("Cannot divide by zero", is_error=True)
                return
            result = a / b
        else:
            format_output(f"Unknown operation: {operation}", is_error=True)
            return
        
        format_output(f"Result: {result}")
    except Exception as e:
        format_output(f"Error performing calculation: {e}", is_error=True)


def cmd_list(args):
    """
    Handle the list command.
    """
    items = ["apple", "banana", "cherry", "date", "elderberry"]
    
    if args.filter:
        items = [item for item in items if args.filter in item]
    
    if args.verbose:
        format_output(f"Found {len(items)} items")
    
    if not items:
        format_output("No items found")
        return
    
    format_output("Items:")
    for i, item in enumerate(items, 1):
        format_output(f"  {i}. {item}")


def main():
    """
    Main function to set up and run the CLI.
    """
    # Create the main parser
    parser = argparse.ArgumentParser(
        description="Example CLI tool demonstrating argparse usage",
        epilog="For more information, see the project documentation.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    
    # Add global options
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose output"
    )
    
    # Create subparsers
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Greet command
    greet_parser = subparsers.add_parser(
        "greet",
        help="Greet a user",
        description="Greet a user with optional formal language"
    )
    greet_parser.add_argument(
        "name",
        help="Name of the person to greet"
    )
    greet_parser.add_argument(
        "--formal",
        action="store_true",
        help="Use formal greeting"
    )
    greet_parser.set_defaults(func=cmd_greet)
    
    # Calculate command
    calculate_parser = subparsers.add_parser(
        "calculate",
        help="Perform calculations",
        description="Perform basic arithmetic operations"
    )
    calculate_parser.add_argument(
        "a",
        type=float,
        help="First number"
    )
    calculate_parser.add_argument(
        "b",
        type=float,
        help="Second number"
    )
    calculate_parser.add_argument(
        "operation",
        choices=["add", "subtract", "multiply", "divide"],
        help="Operation to perform"
    )
    calculate_parser.set_defaults(func=cmd_calculate)
    
    # List command
    list_parser = subparsers.add_parser(
        "list",
        help="List items",
        description="List items with optional filtering"
    )
    list_parser.add_argument(
        "--filter",
        help="Filter items containing this string"
    )
    list_parser.set_defaults(func=cmd_list)
    
    # Parse arguments
    args = parser.parse_args()
    
    # Handle no command case
    if not args.command:
        parser.print_help()
        return
    
    # Execute the command
    try:
        args.func(args)
    except Exception as e:
        format_output(f"Error executing command: {e}", is_error=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
