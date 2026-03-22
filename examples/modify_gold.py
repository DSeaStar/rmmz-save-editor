#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Example: Modify gold amount in save files

This example demonstrates how to modify the gold amount
in RPG Maker MZ/MV save files using the RMMZSaveEditor class.
"""

import sys
import os

# Add parent directory to path to import rmmz_save_editor
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rmmz_save_editor import RMMZSaveEditor


def main():
    editor = RMMZSaveEditor()
    
    # Example 1: Modify a single save file
    print("=" * 50)
    print("Example 1: Modify Single Save")
    print("=" * 50)
    
    save_path = 'save/file0.rmmzsave'  # Save slot 1
    
    if os.path.exists(save_path):
        # Get current gold
        current_gold = editor.get_gold(save_path)
        print(f"Current gold: {current_gold}")
        
        # Set new gold amount
        new_gold = 999999
        editor.set_gold(save_path, new_gold)
        print(f"New gold: {new_gold}")
    else:
        print(f"Save file not found: {save_path}")
    
    # Example 2: Modify all saves
    print("\n" + "=" * 50)
    print("Example 2: Modify All Saves")
    print("=" * 50)
    
    saves = editor.list_saves()
    for slot, filename, gold in saves:
        filepath = os.path.join('save', filename)
        print(f"Processing Slot {slot} ({filename})...")
        editor.set_gold(filepath, 999999)
        print(f"  Gold set to 999999")
    
    # Example 3: Read and verify
    print("\n" + "=" * 50)
    print("Example 3: Verification")
    print("=" * 50)
    
    saves = editor.list_saves()
    for slot, filename, gold in saves:
        print(f"Slot {slot} ({filename}): {gold} G")


if __name__ == '__main__':
    main()
