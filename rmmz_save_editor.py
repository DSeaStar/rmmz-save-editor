#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RPG Maker MZ/MV Save Editor

A Python tool for editing RPG Maker MZ/MV game save files.
Supports modifying gold, character stats, items, variables, and more.

Usage:
    python rmmz_save_editor.py --list
    python rmmz_save_editor.py <save_file> <gold_amount>
    python rmmz_save_editor.py --interactive

Examples:
    python rmmz_save_editor.py save/file0.rmmzsave 999999
    python rmmz_save_editor.py save/file1.rmmzsave 50000
"""

import zlib
import json
import os
import sys
import argparse
from typing import Dict, Any, List, Tuple, Optional


class RMMZSaveEditor:
    """
    RPG Maker MZ/MV Save File Editor
    
    Handles the special save format used by RPG Maker MZ/MV games:
    1. JSON data structure
    2. zlib compression (level 1)
    3. UTF-8 encoding of compressed binary data
    """
    
    @staticmethod
    def utf8_garbage_to_binary(data: bytes) -> bytes:
        """
        Convert UTF-8 encoded binary data back to original binary.
        
        RPG Maker MZ/MV stores compressed binary data as UTF-8 text,
        causing non-ASCII bytes (0x80-0xFF) to be encoded as 2-byte UTF-8 sequences:
        - 0x80-0xBF -> C2 80-C2 BF
        - 0xC0-0xFF -> C3 80-C3 BF
        
        Args:
            data: Raw file bytes with UTF-8 encoding
            
        Returns:
            Original binary data ready for zlib decompression
        """
        result = bytearray()
        i = 0
        while i < len(data):
            b = data[i]
            if b == 0xc2 and i + 1 < len(data):
                # C2 xx -> xx (xx is 80-BF, result is 80-BF)
                next_b = data[i + 1]
                decoded = ((b & 0x1f) << 6) | (next_b & 0x3f)
                result.append(decoded)
                i += 2
            elif b == 0xc3 and i + 1 < len(data):
                # C3 xx -> C0-FF (xx is 80-BF)
                next_b = data[i + 1]
                decoded = ((b & 0x1f) << 6) | (next_b & 0x3f)
                result.append(decoded)
                i += 2
            elif b >= 0x80:
                # Unexpected UTF-8 byte, keep as-is
                result.append(b)
                i += 1
            else:
                # ASCII byte (0x00-0x7F), keep as-is
                result.append(b)
                i += 1
        return bytes(result)
    
    @staticmethod
    def binary_to_utf8_garbage(data: bytes) -> bytes:
        """
        Convert binary data to UTF-8 format (reverse process).
        
        Args:
            data: Binary data (typically zlib compressed)
            
        Returns:
            UTF-8 encoded bytes safe for text file storage
        """
        result = bytearray()
        for b in data:
            if b < 0x80:
                # ASCII byte, keep as-is
                result.append(b)
            else:
                # Non-ASCII byte, encode as 2-byte UTF-8
                # b = 110xxxxx 10xxxxxx
                result.append(0xc0 | (b >> 6))
                result.append(0x80 | (b & 0x3f))
        return bytes(result)
    
    def read_save(self, filepath: str) -> Dict[str, Any]:
        """
        Read and decode a save file.
        
        Args:
            filepath: Path to the save file
            
        Returns:
            Decoded JSON data as Python dictionary
            
        Raises:
            FileNotFoundError: If file doesn't exist
            zlib.error: If decompression fails
            json.JSONDecodeError: If JSON parsing fails
        """
        with open(filepath, 'rb') as f:
            raw = f.read()
        fixed = self.utf8_garbage_to_binary(raw)
        decompressed = zlib.decompress(fixed)
        return json.loads(decompressed.decode('utf-8'))
    
    def write_save(self, filepath: str, data: Dict[str, Any], 
                   create_backup: bool = True) -> None:
        """
        Write data to a save file.
        
        Args:
            filepath: Path to the save file
            data: JSON data to write
            create_backup: Whether to create a .backup file
            
        Raises:
            PermissionError: If file cannot be written
        """
        new_json = json.dumps(data, separators=(',', ':')).encode('utf-8')
        compressed = zlib.compress(new_json, level=1)
        encoded = self.binary_to_utf8_garbage(compressed)
        
        # Create backup if requested and file exists
        if create_backup:
            backup = filepath + '.backup'
            if not os.path.exists(backup) and os.path.exists(filepath):
                os.rename(filepath, backup)
                print(f"Backup created: {backup}")
        
        with open(filepath, 'wb') as f:
            f.write(encoded)
    
    def get_gold(self, filepath: str) -> int:
        """
        Get the gold amount from a save file.
        
        Args:
            filepath: Path to the save file
            
        Returns:
            Current gold amount (0 if not found)
        """
        data = self.read_save(filepath)
        return data.get('party', {}).get('_gold', 0)
    
    def set_gold(self, filepath: str, amount: int, 
                 create_backup: bool = True) -> bool:
        """
        Set the gold amount in a save file.
        
        Args:
            filepath: Path to the save file
            amount: New gold amount
            create_backup: Whether to create a backup
            
        Returns:
            True if successful
        """
        data = self.read_save(filepath)
        if 'party' not in data:
            data['party'] = {}
        data['party']['_gold'] = amount
        self.write_save(filepath, data, create_backup)
        return True
    
    def list_saves(self, save_dir: str = 'save') -> List[Tuple[int, str, int]]:
        """
        List all save files and their gold amounts.
        
        Args:
            save_dir: Directory containing save files
            
        Returns:
            List of tuples (slot_number, filename, gold_amount)
        """
        if not os.path.exists(save_dir):
            print(f"Directory not found: {save_dir}")
            return []
        
        saves = []
        for f in sorted(os.listdir(save_dir)):
            if f.startswith('file') and f.endswith(('.rmmzsave', '.rpgsave')):
                filepath = os.path.join(save_dir, f)
                try:
                    gold = self.get_gold(filepath)
                    # Extract slot number from filename (file0 -> 1, file1 -> 2, etc.)
                    try:
                        slot = int(''.join(filter(str.isdigit, f[:5]))) + 1
                    except ValueError:
                        slot = 0
                    saves.append((slot, f, gold))
                except Exception as e:
                    print(f"Error reading {f}: {e}")
        return saves
    
    def get_character_stats(self, filepath: str, 
                           character_index: int) -> Optional[Dict[str, Any]]:
        """
        Get character stats from a save file.
        
        Args:
            filepath: Path to the save file
            character_index: Character index (0-based)
            
        Returns:
            Character stats dictionary or None if not found
        """
        data = self.read_save(filepath)
        actors = data.get('actors', [])
        if character_index < len(actors):
            return {
                'hp': actors[character_index].get('_hp', 0),
                'mp': actors[character_index].get('_mp', 0),
                'level': actors[character_index].get('_level', 1),
                'exp': actors[character_index].get('_exp', 0),
            }
        return None
    
    def set_character_stats(self, filepath: str, character_index: int,
                           hp: Optional[int] = None,
                           mp: Optional[int] = None,
                           level: Optional[int] = None) -> bool:
        """
        Set character stats in a save file.
        
        Args:
            filepath: Path to the save file
            character_index: Character index (0-based)
            hp: New HP value (optional)
            mp: New MP value (optional)
            level: New level (optional)
            
        Returns:
            True if successful
        """
        data = self.read_save(filepath)
        actors = data.get('actors', [])
        
        if character_index >= len(actors):
            print(f"Character index {character_index} not found")
            return False
        
        if hp is not None:
            actors[character_index]['_hp'] = hp
        if mp is not None:
            actors[character_index]['_mp'] = mp
        if level is not None:
            actors[character_index]['_level'] = level
        
        self.write_save(filepath, data)
        return True


def interactive_mode(editor: RMMZSaveEditor):
    """Run interactive mode for user-friendly editing."""
    print("=" * 50)
    print("RPG Maker MZ/MV Save Editor - Interactive Mode")
    print("=" * 50)
    
    # List saves
    saves = editor.list_saves()
    if not saves:
        print("No save files found in 'save' directory!")
        return
    
    print("\nSave files:")
    print("-" * 40)
    for slot, filename, gold in saves:
        print(f"  [{slot}] {filename} - Gold: {gold}")
    
    # Select save
    while True:
        try:
            choice = int(input("\nSelect save file (number): "))
            valid_slots = [s[0] for s in saves]
            if choice in valid_slots:
                break
            print("Invalid selection!")
        except ValueError:
            print("Please enter a number!")
    
    selected = next(s for s in saves if s[0] == choice)
    save_path = os.path.join('save', selected[1])
    
    # Select action
    print("\nActions:")
    print("  1. Modify gold")
    print("  2. Modify character stats")
    print("  3. View save data structure")
    
    action = input("\nSelect action (1-3): ").strip()
    
    if action == '1':
        # Modify gold
        current = editor.get_gold(save_path)
        print(f"\nCurrent gold: {current}")
        
        while True:
            try:
                new_amount = int(input("Enter new gold amount: "))
                if new_amount >= 0:
                    break
                print("Amount must be positive!")
            except ValueError:
                print("Please enter a valid number!")
        
        confirm = input(f"Set gold to {new_amount}? (y/n): ").lower()
        if confirm == 'y':
            editor.set_gold(save_path, new_amount)
            print("Gold modified successfully!")
        else:
            print("Cancelled.")
    
    elif action == '2':
        # Modify character stats
        data = editor.read_save(save_path)
        actors = data.get('actors', [])
        
        print(f"\nFound {len(actors)} characters")
        for i, actor in enumerate(actors):
            name = actor.get('_name', f'Character {i+1}')
            level = actor.get('_level', 1)
            print(f"  [{i}] {name} (Lv.{level})")
        
        try:
            char_idx = int(input("\nSelect character: "))
            if char_idx < 0 or char_idx >= len(actors):
                print("Invalid character!")
                return
        except ValueError:
            print("Invalid input!")
            return
        
        stats = editor.get_character_stats(save_path, char_idx)
        print(f"\nCurrent stats: HP={stats['hp']}, MP={stats['mp']}, Level={stats['level']}")
        
        print("\nEnter new values (leave blank to keep current):")
        hp_input = input("HP: ").strip()
        mp_input = input("MP: ").strip()
        level_input = input("Level: ").strip()
        
        hp = int(hp_input) if hp_input else None
        mp = int(mp_input) if mp_input else None
        level = int(level_input) if level_input else None
        
        editor.set_character_stats(save_path, char_idx, hp, mp, level)
        print("Stats modified!")
    
    elif action == '3':
        # View structure
        data = editor.read_save(save_path)
        print("\nSave file structure:")
        print("-" * 40)
        print(json.dumps(list(data.keys()), indent=2))
        
        explore = input("\nExplore a section? (enter key name or 'no'): ").strip()
        if explore in data:
            print(f"\n{explore}:")
            print(json.dumps(data[explore], indent=2, default=str)[:2000])


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='RPG Maker MZ/MV Save Editor',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python rmmz_save_editor.py --list
  python rmmz_save_editor.py save/file0.rmmzsave 999999
  python rmmz_save_editor.py --interactive
        """
    )
    
    parser.add_argument('save_file', nargs='?',
                       help='Path to save file')
    parser.add_argument('gold_amount', nargs='?', type=int,
                       help='New gold amount')
    parser.add_argument('--list', '-l', action='store_true',
                       help='List all save files')
    parser.add_argument('--interactive', '-i', action='store_true',
                       help='Run interactive mode')
    parser.add_argument('--backup', '-b', action='store_true', default=True,
                       help='Create backup files (default: True)')
    parser.add_argument('--no-backup', dest='backup', action='store_false',
                       help='Do not create backup files')
    
    args = parser.parse_args()
    
    editor = RMMZSaveEditor()
    
    # List mode
    if args.list:
        print("Save files:")
        print("-" * 40)
        for slot, filename, gold in editor.list_saves():
            print(f"  Slot {slot} ({filename}): {gold} G")
        return
    
    # Interactive mode
    if args.interactive:
        interactive_mode(editor)
        return
    
    # Direct modification mode
    if args.save_file and args.gold_amount is not None:
        if not os.path.exists(args.save_file):
            print(f"Error: File not found: {args.save_file}")
            sys.exit(1)
        
        print(f"Processing: {args.save_file}")
        current = editor.get_gold(args.save_file)
        print(f"Current gold: {current}")
        
        editor.set_gold(args.save_file, args.gold_amount, args.backup)
        print(f"New gold: {args.gold_amount}")
        print("Done!")
        return
    
    # No arguments, show help
    parser.print_help()


if __name__ == '__main__':
    main()
