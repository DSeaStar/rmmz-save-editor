#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Example: Batch edit multiple values

This example demonstrates how to perform complex batch edits
on save files, including gold, items, and all character stats.
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rmmz_save_editor import RMMZSaveEditor


def max_out_character(data, character_index):
    """Max out all stats for a character."""
    if character_index >= len(data.get('actors', [])):
        return False
    
    actor = data['actors'][character_index]
    
    # Basic stats
    actor['_hp'] = 9999
    actor['_mp'] = 999
    actor['_level'] = 99
    actor['_exp'] = 9999999
    
    # Parameters (Max HP, Max MP, ATK, DEF, MAT, MDF, AGI, LUK)
    if '_params' in actor:
        actor['_params'] = [9999, 999, 999, 999, 999, 999, 999, 999]
    
    # Learn all skills (if skill IDs are sequential)
    # actor['_skills'] = list(range(1, 200))
    
    return True


def add_items(data, items_dict):
    """
    Add items to inventory.
    
    Args:
        data: Save data dictionary
        items_dict: Dictionary of {item_id: quantity}
    """
    if 'party' not in data:
        data['party'] = {}
    if '_items' not in data['party']:
        data['party']['_items'] = {}
    
    for item_id, quantity in items_dict.items():
        data['party']['_items'][str(item_id)] = quantity


def set_variables(data, variables_dict):
    """
    Set game variables.
    
    Args:
        data: Save data dictionary
        variables_dict: Dictionary of {variable_id: value}
    """
    if 'variables' not in data:
        data['variables'] = []
    
    # Ensure list is long enough
    max_id = max(variables_dict.keys()) if variables_dict else 0
    while len(data['variables']) <= max_id:
        data['variables'].append(0)
    
    for var_id, value in variables_dict.items():
        data['variables'][var_id] = value


def set_switches(data, switches_dict):
    """
    Set game switches.
    
    Args:
        data: Save data dictionary
        switches_dict: Dictionary of {switch_id: True/False}
    """
    if 'switches' not in data:
        data['switches'] = []
    
    # Ensure list is long enough
    max_id = max(switches_dict.keys()) if switches_dict else 0
    while len(data['switches']) <= max_id:
        data['switches'].append(False)
    
    for switch_id, value in switches_dict.items():
        data['switches'][switch_id] = value


def main():
    editor = RMMZSaveEditor()
    save_path = 'save/file0.rmmzsave'
    
    if not os.path.exists(save_path):
        print(f"Save file not found: {save_path}")
        return
    
    print("=" * 60)
    print("Batch Edit Example")
    print("=" * 60)
    
    # Read current data
    data = editor.read_save(save_path)
    
    # 1. Set gold
    print("\n1. Setting gold to 999999...")
    if 'party' not in data:
        data['party'] = {}
    data['party']['_gold'] = 999999
    
    # 2. Max out all characters
    print("2. Maxing out all characters...")
    actor_count = len(data.get('actors', []))
    for i in range(actor_count):
        max_out_character(data, i)
        print(f"   Character {i} maxed out")
    
    # 3. Add items
    print("3. Adding items...")
    items_to_add = {
        1: 99,   # Item ID 1 x99
        2: 99,   # Item ID 2 x99
        3: 99,   # Item ID 3 x99
    }
    add_items(data, items_to_add)
    print(f"   Added {len(items_to_add)} types of items")
    
    # 4. Set variables (for game progression)
    print("4. Setting variables...")
    variables_to_set = {
        1: 100,   # Example: Play time
        2: 50,    # Example: Kill count
    }
    set_variables(data, variables_to_set)
    print(f"   Set {len(variables_to_set)} variables")
    
    # 5. Set switches (for event flags)
    print("5. Setting switches...")
    switches_to_set = {
        1: True,   # Example: Tutorial completed
        2: True,   # Example: Boss defeated
    }
    set_switches(data, switches_to_set)
    print(f"   Set {len(switches_to_set)} switches")
    
    # Save changes
    print("\nSaving changes...")
    editor.write_save(save_path, data)
    
    # Verification
    print("\n" + "=" * 60)
    print("Verification")
    print("=" * 60)
    
    data = editor.read_save(save_path)
    print(f"Gold: {data['party']['_gold']}")
    print(f"Characters: {len(data['actors'])}")
    print(f"Items: {len(data.get('party', {}).get('_items', {}))}")
    
    print("\nBatch edit complete!")


if __name__ == '__main__':
    main()
