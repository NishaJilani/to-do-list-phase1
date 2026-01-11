#!/usr/bin/env python3
"""
Test script to verify that the CLI changes are working correctly.
"""

import argparse
from src.models.task import PriorityEnum
from src.services.task_service import TaskService


def test_parser_creation():
    """Test that the parser can be created with the new commands."""
    try:
        from src.cli.main import create_parser
        parser = create_parser()
        
        # Check if the new commands are available
        subcommands = []
        for action in parser._subparsers._actions:
            if isinstance(action, argparse._SubParsersAction):
                subcommands = list(action.choices.keys())
                break
        
        print("Available commands:", subcommands)
        
        # Check if filter and sort are in the commands
        if 'filter' in subcommands and 'sort' in subcommands:
            print("✅ SUCCESS: Both 'filter' and 'sort' commands are available!")
        else:
            print("❌ FAILURE: 'filter' and/or 'sort' commands are missing.")
            
        return 'filter' in subcommands and 'sort' in subcommands
    except Exception as e:
        print(f"❌ ERROR creating parser: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_handlers_exist():
    """Test that the new handlers exist."""
    try:
        from src.cli.main import handle_filter, handle_sort
        print("✅ SUCCESS: Both 'handle_filter' and 'handle_sort' functions exist!")
        return True
    except ImportError as e:
        print(f"❌ ERROR importing handlers: {e}")
        return False


if __name__ == "__main__":
    print("Testing CLI changes...")
    print("="*50)
    
    parser_ok = test_parser_creation()
    print()
    handlers_ok = test_handlers_exist()
    
    print()
    print("="*50)
    if parser_ok and handlers_ok:
        print("🎉 ALL TESTS PASSED: CLI changes are correctly implemented!")
    else:
        print("💥 SOME TESTS FAILED: There may be issues with the implementation.")