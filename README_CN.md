# RPG Maker MZ/MV 存档编辑器

中文 | [English](README.md)

用于编辑 RPG Maker MZ/MV 游戏存档文件的 Python 工具。可以修改金币、物品、角色属性等。

## 🎮 功能特性

- ✅ 自动识别 RPG Maker MZ/MV 存档格式
- ✅ 解码/编码存档文件
- ✅ 修改金币数量
- ✅ 修改角色属性（HP、MP、等级等）
- ✅ 修改物品和变量
- ✅ 自动创建备份
- ✅ 命令行界面
- ✅ Python API 供高级使用

## 📦 安装

### 系统要求
- Python 3.6 或更高版本
- 无外部依赖（仅使用标准库）

### 下载
```bash
git clone https://github.com/yourusername/rmmz-save-editor.git
cd rmmz-save-editor
```

或从 [Releases](../../releases) 下载最新版本。

## 🚀 快速开始

### 命令行使用

```bash
# 列出所有存档文件及其金币数量
python rmmz_save_editor.py --list

# 修改存档槽位1的金币
python rmmz_save_editor.py save/file0.rmmzsave 999999

# 修改存档槽位2的金币
python rmmz_save_editor.py save/file1.rmmzsave 999999

# 交互式模式
python rmmz_save_editor.py --interactive
```

### Python API

```python
from rmmz_save_editor import RMMZSaveEditor

editor = RMMZSaveEditor()

# 读取金币数量
current_gold = editor.get_gold('save/file0.rmmzsave')
print(f"当前金币: {current_gold}")

# 修改金币
editor.set_gold('save/file0.rmmzsave', 999999)
print("金币修改完成！")

# 读取所有存档数据
data = editor.read_save('save/file0.rmmzsave')

# 修改角色HP
data['actors'][0]['_hp'] = 9999

# 写回文件
editor.write_save('save/file0.rmmzsave', data)
```

## 📁 存档文件对应关系

| 游戏内存档槽位 | MZ 文件名 | MV 文件名 |
|--------------|-----------|-----------|
| 存档1 | `file0.rmmzsave` | `file0.rpgsave` |
| 存档2 | `file1.rmmzsave` | `file1.rpgsave` |
| 存档3 | `file2.rmmzsave` | `file2.rpgsave` |
| 全局信息 | `global.rmmzsave` | `global.rpgsave` |
| 配置 | `config.rmmzsave` | `config.rpgsave` |

## 💰 可修改的数值

### 金币
```python
data['party']['_gold'] = 999999
```

### 角色属性
```python
# 角色1（索引0）
data['actors'][0]['_hp'] = 9999      # HP
data['actors'][0]['_mp'] = 999       # MP
data['actors'][0]['_level'] = 99     # 等级
```

### 物品
```python
# 物品ID 1，数量99
data['party']['_items']['1'] = 99
```

### 变量
```python
# 变量1 = 100
data['variables'][1] = 100
```

### 开关
```python
# 开关1 = ON
data['switches'][1] = True
```

## ⚠️ 重要提示

1. **关闭游戏**：编辑存档前确保游戏完全关闭，防止内存缓存覆盖修改
2. **Steam云存档**：如果游戏使用Steam云存档，可能需要先禁用云同步
3. **始终备份**：工具会自动创建 `.backup` 文件，但建议备份整个 `save/` 文件夹
4. **不要设置过大数值**：过大的数值可能导致游戏崩溃或异常
5. **验证JSON格式**：确保修改后的JSON格式正确

## 🔧 技术细节

### 存档文件格式

RPG Maker MZ/MV 使用特殊的存档格式：

1. **数据结构**: JSON 格式
2. **压缩**: zlib (pako) level 1
3. **编码**: 压缩后的二进制数据被 UTF-8 编码
   - 例如：`0xED` → `0xC3 0xAD`
4. **文件扩展名**: `.rmmzsave` (MZ) 或 `.rpgsave` (MV)

### 编解码流程

```
存档文件 → UTF-8解码 → zlib解压 → JSON
JSON → zlib压缩 (level 1) → UTF-8编码 → 存档文件
```

### 核心算法

```python
# UTF-8编码的二进制数据还原
def utf8_garbage_to_binary(data):
    result = bytearray()
    i = 0
    while i < len(data):
        b = data[i]
        if b == 0xc2 and i + 1 < len(data):
            # C2 xx → xx
            next_b = data[i + 1]
            decoded = ((b & 0x1f) << 6) | (next_b & 0x3f)
            result.append(decoded)
            i += 2
        elif b == 0xc3 and i + 1 < len(data):
            # C3 xx → C0-FF
            next_b = data[i + 1]
            decoded = ((b & 0x1f) << 6) | (next_b & 0x3f)
            result.append(decoded)
            i += 2
        elif b >= 0x80:
            result.append(b)
            i += 1
        else:
            result.append(b)
            i += 1
    return bytes(result)

# 二进制数据编码为UTF-8格式
def binary_to_utf8_garbage(data):
    result = bytearray()
    for b in data:
        if b < 0x80:
            result.append(b)
        else:
            result.append(0xc0 | (b >> 6))
            result.append(0x80 | (b & 0x3f))
    return bytes(result)
```

## 🐛 故障排除

### 无法解码存档文件
- 验证文件是否为有效的RPG Maker存档
- 某些游戏可能使用了额外的加密

### 游戏无法读取修改后的存档
- 从 `.backup` 文件恢复
- 确保修改前游戏已关闭
- 检查Steam云存档是否覆盖了本地文件

### 金币数量没有变化
- 确认修改的是正确的存档槽位
- 确保修改后重新启动了游戏
- 检查是否有多个存档目录

### 权限被拒绝
- 以管理员身份运行
- 检查文件权限
- 确保游戏未在运行

## 📂 项目结构

```
rmmz-save-editor/
├── README.md                 # 英文文档
├── README_CN.md             # 中文文档
├── LICENSE                  # MIT许可证
├── rmmz_save_editor.py      # 主工具
├── examples/                # 示例脚本
│   ├── modify_gold.py       # 修改金币
│   ├── modify_stats.py      # 修改属性
│   └── batch_edit.py        # 批量编辑
└── tests/                   # 单元测试
    └── test_editor.py
```

## 🤝 贡献

欢迎贡献！请随时提交Pull Request。

1. Fork 本仓库
2. 创建你的功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交你的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📜 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

## 🙏 致谢

- RPG Maker MZ/MV by Kadokawa Corporation
- pako.js 压缩库（RPG Maker使用）
- Python 标准库 zlib 模块

## 📧 支持

如果你有任何问题或建议，请：

1. 查看 [故障排除](#故障排除) 部分
2. 搜索 [现有issues](../../issues)
3. 创建新issue并提供详细信息

---

**免责声明**: 本工具仅供学习研究使用。请尊重游戏开发者，负责任地使用。修改存档前务必备份。
