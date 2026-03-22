# GitHub 发布指南

这份指南将帮助你把这个项目发布到 GitHub 上。

## 📂 项目文件清单

确保以下文件都已准备好：

```
rmmz-save-editor/
├── README.md                 ✅ 英文说明文档
├── README_CN.md             ✅ 中文说明文档
├── LICENSE                  ✅ MIT许可证
├── requirements.txt         ✅ 依赖说明
├── .gitignore              ✅ Git忽略文件
├── rmmz_save_editor.py      ✅ 主程序文件
├── examples/                ✅ 示例代码目录
│   ├── modify_gold.py
│   ├── modify_stats.py
│   └── batch_edit.py
├── tests/                   ✅ 测试目录
│   └── test_editor.py
└── GITHUB_PUBLISH_GUIDE.md  ✅ 本文件
```

## 🚀 发布步骤

### 步骤1: 创建GitHub仓库

1. 打开 [GitHub](https://github.com) 并登录
2. 点击右上角的 "+" 按钮，选择 "New repository"
3. 填写仓库信息：
   - **Repository name**: `rmmz-save-editor`
   - **Description**: `A Python tool for editing RPG Maker MZ/MV game save files`
   - **Visibility**: 选择 Public（公开）或 Private（私有）
   - **Initialize**: 不要勾选任何选项（我们已经准备了文件）
4. 点击 "Create repository"

### 步骤2: 初始化本地Git仓库

打开 PowerShell 或命令行，进入项目目录：

```powershell
cd C:\Users\Sea_Star\github\rmmz-save-editor

# 初始化Git仓库
git init

# 添加所有文件
git add .

# 提交
git commit -m "Initial commit: RPG Maker MZ/MV Save Editor"
```

### 步骤3: 关联GitHub仓库

在GitHub仓库页面，点击 "Code" 按钮，复制HTTPS或SSH地址。

然后运行：

```powershell
# 添加远程仓库（替换为你的仓库地址）
git remote add origin https://github.com/你的用户名/rmmz-save-editor.git

# 推送到GitHub
git branch -M main
git push -u origin main
```

### 步骤4: 验证发布

1. 刷新GitHub仓库页面
2. 确认所有文件都已上传
3. 检查README是否正确显示

## 🏷️ 创建Release（可选但推荐）

为了让用户更容易下载，建议创建Release：

1. 在GitHub仓库页面，点击右侧的 "Releases"
2. 点击 "Create a new release"
3. 填写信息：
   - **Tag**: `v1.0.0`
   - **Title**: `v1.0.0 - Initial Release`
   - **Description**: 
     ```
     First release of RPG Maker MZ/MV Save Editor
     
     Features:
     - Edit gold amount
     - Edit character stats (HP, MP, Level)
     - Edit items and variables
     - Batch operations
     - Automatic backup
     ```
4. 点击 "Publish release"

## 📝 发布后维护

### 更新代码

```powershell
# 修改代码后
git add .
git commit -m "描述你的更改"
git push origin main
```

### 添加新功能分支

```powershell
# 创建新分支
git checkout -b feature/新功能名称

# 开发完成后合并回主分支
git checkout main
git merge feature/新功能名称
git push origin main
```

## 🔗 分享你的项目

发布后，你可以分享这个链接：
```
https://github.com/你的用户名/rmmz-save-editor
```

## 💡 进阶配置

### 添加GitHub Actions（自动测试）

创建 `.github/workflows/python.yml`：

```yaml
name: Python Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.8'
    - name: Run tests
      run: |
        python -m pytest tests/ -v
```

### 添加 topics（标签）

在GitHub仓库页面，点击右侧齿轮图标添加topics：
- rpg-maker
- save-editor
- python
- game-hacking
- rmmz
- rmmv

## 📊 查看统计

发布后，你可以在GitHub上查看：
- Stars（收藏数）
- Forks（分叉数）
- Watchers（关注者）
- Traffic（访问量统计）

## ⚠️ 注意事项

1. **不要提交真实的存档文件** - 已在 `.gitignore` 中排除
2. **保护个人隐私** - 确保代码中没有个人信息
3. **许可证** - 本项目使用MIT许可证，允许自由使用和修改
4. **免责声明** - 用户需自行承担使用风险

## 🆘 常见问题

### Q: Push被拒绝？
A: 确保你有写权限，或者检查远程URL是否正确：
```powershell
git remote -v
git remote set-url origin https://github.com/用户名/仓库名.git
```

### Q: 如何删除已提交的文件？
A: 
```powershell
git rm --cached 文件名
git commit -m "Remove file"
git push origin main
```

### Q: 如何更新README？
A: 直接修改 `README.md`，然后：
```powershell
git add README.md
git commit -m "Update README"
git push origin main
```

---

**祝发布顺利！** 🎉
