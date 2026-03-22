#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unit tests for RMMZSaveEditor

Run tests with: pytest tests/test_editor.py -v
"""

import unittest
import sys
import os
import tempfile
import json
import zlib

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rmmz_save_editor import RMMZSaveEditor


class TestEncodingDecoding(unittest.TestCase):
    """Test the encoding/decoding functions."""
    
    def setUp(self):
        self.editor = RMMZSaveEditor()
    
    def test_utf8_garbage_to_binary_ascii(self):
        """Test decoding ASCII bytes (should remain unchanged)."""
        data = b'Hello World'
        result = self.editor.utf8_garbage_to_binary(data)
        self.assertEqual(result, data)
    
    def test_utf8_garbage_to_binary_c2(self):
        """Test decoding C2 xx sequences."""
        # C2 80 -> 80, C2 BF -> BF
        data = bytes([0xc2, 0x80, 0xc2, 0xbf])
        result = self.editor.utf8_garbage_to_binary(data)
        self.assertEqual(result, bytes([0x80, 0xbf]))
    
    def test_utf8_garbage_to_binary_c3(self):
        """Test decoding C3 xx sequences."""
        # C3 80 -> C0, C3 BF -> FF
        data = bytes([0xc3, 0x80, 0xc3, 0xbf])
        result = self.editor.utf8_garbage_to_binary(data)
        self.assertEqual(result, bytes([0xc0, 0xff]))
    
    def test_roundtrip(self):
        """Test encoding and decoding roundtrip."""
        original = bytes([0x00, 0x50, 0x80, 0xed, 0xff])
        encoded = self.editor.binary_to_utf8_garbage(original)
        decoded = self.editor.utf8_garbage_to_binary(encoded)
        self.assertEqual(decoded, original)


class TestSaveOperations(unittest.TestCase):
    """Test save file operations."""
    
    def setUp(self):
        self.editor = RMMZSaveEditor()
        self.temp_dir = tempfile.mkdtemp()
        self.test_file = os.path.join(self.temp_dir, 'test.rmmzsave')
        
        # Create a test save file
        test_data = {
            'party': {
                '_gold': 1234
            },
            'actors': [
                {
                    '_name': 'Hero',
                    '_hp': 100,
                    '_mp': 50,
                    '_level': 5
                }
            ]
        }
        self._create_save_file(self.test_file, test_data)
    
    def tearDown(self):
        """Clean up temp files."""
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def _create_save_file(self, filepath, data):
        """Helper to create a valid save file."""
        json_data = json.dumps(data, separators=(',', ':')).encode('utf-8')
        compressed = zlib.compress(json_data, level=1)
        encoded = self.editor.binary_to_utf8_garbage(compressed)
        with open(filepath, 'wb') as f:
            f.write(encoded)
    
    def test_read_save(self):
        """Test reading a save file."""
        data = self.editor.read_save(self.test_file)
        self.assertEqual(data['party']['_gold'], 1234)
        self.assertEqual(data['actors'][0]['_name'], 'Hero')
    
    def test_get_gold(self):
        """Test getting gold amount."""
        gold = self.editor.get_gold(self.test_file)
        self.assertEqual(gold, 1234)
    
    def test_set_gold(self):
        """Test setting gold amount."""
        self.editor.set_gold(self.test_file, 9999)
        gold = self.editor.get_gold(self.test_file)
        self.assertEqual(gold, 9999)
    
    def test_set_gold_creates_party(self):
        """Test that set_gold creates party dict if missing."""
        # Create file without party
        test_file2 = os.path.join(self.temp_dir, 'test2.rmmzsave')
        self._create_save_file(test_file2, {})
        
        self.editor.set_gold(test_file2, 5000)
        gold = self.editor.get_gold(test_file2)
        self.assertEqual(gold, 5000)
    
    def test_write_save_creates_backup(self):
        """Test that write_save creates backup."""
        data = self.editor.read_save(self.test_file)
        data['party']['_gold'] = 7777
        
        self.editor.write_save(self.test_file, data)
        
        backup_file = self.test_file + '.backup'
        self.assertTrue(os.path.exists(backup_file))
    
    def test_get_character_stats(self):
        """Test getting character stats."""
        stats = self.editor.get_character_stats(self.test_file, 0)
        self.assertIsNotNone(stats)
        self.assertEqual(stats['hp'], 100)
        self.assertEqual(stats['mp'], 50)
        self.assertEqual(stats['level'], 5)
    
    def test_get_character_stats_invalid_index(self):
        """Test getting stats for invalid character index."""
        stats = self.editor.get_character_stats(self.test_file, 999)
        self.assertIsNone(stats)
    
    def test_set_character_stats(self):
        """Test setting character stats."""
        result = self.editor.set_character_stats(
            self.test_file, 0, hp=999, mp=999, level=99
        )
        self.assertTrue(result)
        
        stats = self.editor.get_character_stats(self.test_file, 0)
        self.assertEqual(stats['hp'], 999)
        self.assertEqual(stats['mp'], 999)
        self.assertEqual(stats['level'], 99)


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and error handling."""
    
    def setUp(self):
        self.editor = RMMZSaveEditor()
    
    def test_empty_data(self):
        """Test encoding empty data."""
        result = self.editor.binary_to_utf8_garbage(b'')
        self.assertEqual(result, b'')
    
    def test_all_ascii(self):
        """Test encoding all ASCII bytes."""
        data = bytes(range(0x80))  # 0x00 to 0x7F
        result = self.editor.binary_to_utf8_garbage(data)
        self.assertEqual(result, data)  # Should remain unchanged
    
    def test_all_high_bytes(self):
        """Test encoding all high bytes."""
        data = bytes(range(0x80, 0x100))  # 0x80 to 0xFF
        result = self.editor.binary_to_utf8_garbage(data)
        # Should be exactly twice as long (each byte -> 2 bytes)
        self.assertEqual(len(result), len(data) * 2)


if __name__ == '__main__':
    unittest.main()
