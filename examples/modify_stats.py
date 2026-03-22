#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Example: Modify character stats

This example demonstrates how to modify character stats
(HP, MP, Level) in RPG Maker MZ/MV save files.
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rmmz_save_editor import RMMZSaveEditor


def main():
    editor = RMMZSaveEditor()
    save_path = 'save/file0.rmmzsave'
    
    if not os.path.exists(save_path):
        print(f"Save file not found: {save_path}")
        return
    
    # Read save data
    data = editor.read_save(save_path)
    
    # Get actors (characters)
    actors = data.get('actors', [])
    print(f"Found {len(actors)} characters")
    print("-" * 50)
    
    # Display character info
    for i, actor in enumerate(actors):
        name = actor.get('_name', f'Character {i+1}')
        hp = actor.get('_hp', 0)
        mp = actor.get('_mp', 0)
        level = actor.get('_level', 1)
        exp = actor.get('_exp', 0)
        
        print(f"Character {i}: {name}")
        print(f"  HP: {hp}")
        print(f"  MP: {mp}")
        print(f"  Level: {level}")
        print(f"  EXP: {exp}")
        print()
    
    # Example: Modify first character's stats
    if len(actors) > 0:
        print("Modifying Character 0...")
        
        # Method 1: Using set_character_stats
        editor.set_character_stats(
            save_path,
            character_index=0,
            hp=9999,
            mp=999,
            level=99
        )
        print("Stats modified using set_character_stats()")
        
        # Verify changes
        stats = editor.get_character_stats(save_path, 0)
        print(f"\nNew stats:")
        print(f"  HP: {stats['hp']}")
        print(f"  MP: {stats['mp']}")
        print(f"  Level: {stats['level']}")
        
        # Method 2: Direct data manipulation
        # This allows modifying other stats not covered by the method
        data = editor.read_save(save_path)
        
        # Modify EXP
        data['actors'][0]['_exp'] = 9999999
        
        # Modify max HP/MP (if using params)
        # Note: params array contains various stats
        # [0]=Max HP, [1]=Max MP, [2]=ATK, [3]=DEF, [4]=MAT, [5]=MDF, [6]=AGI, [7]=LUK
        if '_params' in data['actors'][0]:
            data['actors'][0]['_params'][0] = 9999  # Max HP
            data['actors'][0]['_params'][1] = 999   # Max MP
            data['actors'][0]['_params'][2] = 999   # ATK
            print("\nAlso set Max HP/MP and ATK to 999")
        
        # Write back
        editor.write_save(save_path, data)
        print("Direct modification complete!")


if __name__ == '__main__':
    main()
