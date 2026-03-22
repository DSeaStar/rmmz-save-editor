# RPG Maker MZ/MV Save Editor

[中文](README_CN.md) | English

A Python tool for editing RPG Maker MZ/MV game save files. Modify gold, items, character stats, and more.

## 🎮 Features

- ✅ Automatic recognition of RPG Maker MZ/MV save format
- ✅ Decode/encode save files
- ✅ Modify gold amount
- ✅ Modify character stats (HP, MP, Level, etc.)
- ✅ Modify items and variables
- ✅ Automatic backup creation
- ✅ Command-line interface
- ✅ Python API for advanced usage

## 📦 Installation

### Requirements
- Python 3.6 or higher
- No external dependencies (uses only standard library)

### Download
```bash
git clone https://github.com/yourusername/rmmz-save-editor.git
cd rmmz-save-editor
```

Or download the latest release from [Releases](../../releases).

## 🚀 Quick Start

### Command Line Usage

```bash
# List all save files and their gold amounts
python rmmz_save_editor.py --list

# Modify gold in save slot 1
python rmmz_save_editor.py save/file0.rmmzsave 999999

# Modify gold in save slot 2
python rmmz_save_editor.py save/file1.rmmzsave 999999

# Interactive mode
python rmmz_save_editor.py --interactive
```

### Python API

```python
from rmmz_save_editor import RMMZSaveEditor

editor = RMMZSaveEditor()

# Read gold amount
current_gold = editor.get_gold('save/file0.rmmzsave')
print(f"Current gold: {current_gold}")

# Modify gold
editor.set_gold('save/file0.rmmzsave', 999999)
print("Gold modified!")

# Read all save data
data = editor.read_save('save/file0.rmmzsave')

# Modify character HP
data['actors'][0]['_hp'] = 9999

# Write back
editor.write_save('save/file0.rmmzsave', data)
```

## 📁 Save File Mapping

| In-Game Slot | MZ Filename | MV Filename |
|--------------|-------------|-------------|
| Save 1 | `file0.rmmzsave` | `file0.rpgsave` |
| Save 2 | `file1.rmmzsave` | `file1.rpgsave` |
| Save 3 | `file2.rmmzsave` | `file2.rpgsave` |
| Global | `global.rmmzsave` | `global.rpgsave` |
| Config | `config.rmmzsave` | `config.rpgsave` |

## 💰 Editable Values

### Gold
```python
data['party']['_gold'] = 999999
```

### Character Stats
```python
# Character 1 (index 0)
data['actors'][0]['_hp'] = 9999      # HP
data['actors'][0]['_mp'] = 999       # MP
data['actors'][0]['_level'] = 99     # Level
```

### Items
```python
# Item ID 1, quantity 99
data['party']['_items']['1'] = 99
```

### Variables
```python
# Variable 1 = 100
data['variables'][1] = 100
```

### Switches
```python
# Switch 1 = ON
data['switches'][1] = True
```

## ⚠️ Important Notes

1. **Close the game** before editing saves to prevent memory cache from overwriting your changes
2. **Steam Cloud Save**: If the game uses Steam cloud saves, you may need to disable cloud sync first
3. **Always backup**: The tool automatically creates `.backup` files, but it's recommended to backup the entire `save/` folder
4. **Don't set values too high**: Extremely large numbers may cause game crashes or glitches
5. **Verify JSON format**: Ensure the modified JSON is valid

## 🔧 Technical Details

### Save File Format

RPG Maker MZ/MV uses a special save format:

1. **Data Structure**: JSON format
2. **Compression**: zlib (pako) level 1
3. **Encoding**: Compressed binary data is UTF-8 encoded
   - Example: `0xED` → `0xC3 0xAD`
4. **File Extensions**: `.rmmzsave` (MZ) or `.rpgsave` (MV)

### Encoding/Decoding Process

```
Save File → UTF-8 Decode → zlib Decompress → JSON
JSON → zlib Compress (level 1) → UTF-8 Encode → Save File
```

## 🐛 Troubleshooting

### Cannot decode save file
- Verify the file is a valid RPG Maker save
- Some games may use additional encryption

### Game cannot load modified save
- Restore from `.backup` file
- Ensure game was closed before editing
- Check if Steam cloud save overwrote local file

### Gold amount didn't change
- Verify you edited the correct save slot
- Ensure game was restarted after modification
- Check for multiple save directories

### Permission denied
- Run as administrator
- Check file permissions
- Ensure game is not running

## 📂 Project Structure

```
rmmz-save-editor/
├── README.md                 # This file
├── README_CN.md             # Chinese documentation
├── LICENSE                  # MIT License
├── rmmz_save_editor.py      # Main tool
├── examples/                # Example scripts
│   ├── modify_gold.py
│   ├── modify_stats.py
│   └── batch_edit.py
└── tests/                   # Unit tests
    └── test_editor.py
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- RPG Maker MZ/MV by Kadokawa Corporation
- pako.js compression library (used by RPG Maker)
- Python standard library zlib module

## 📧 Support

If you have any questions or issues, please:

1. Check the [Troubleshooting](#troubleshooting) section
2. Search [existing issues](../../issues)
3. Create a new issue with detailed information

---

**Disclaimer**: This tool is for educational purposes. Please respect game developers and use responsibly. Always backup your save files before modification.
