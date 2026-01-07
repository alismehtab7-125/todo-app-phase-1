"""
Main entry point for the Todo In-Memory Python Console App.

This module serves as the entry point for the application and initializes the CLI interface.
"""
from .cli.todo_cli import main as cli_main


def main():
    """
    Main entry point function for the application.
    """
    cli_main()


if __name__ == "__main__":
    main()