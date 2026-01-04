"""
Main entry point for the console todo application.
This module allows the application to be run as a module: python -m src.todo_app
"""

from .cli.main import main

if __name__ == "__main__":
    main()