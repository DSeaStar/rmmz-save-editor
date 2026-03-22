@echo off
chcp 65001 >nul
echo ========================================
echo RPG Maker Save Editor - 发布命令
echo GitHub用户: DSeaStar
echo ========================================
echo.
echo 请按顺序执行以下命令：
echo.
echo [步骤1] 进入项目目录
echo cd C:\Users\Sea_Star\github\rmmz-save-editor
echo.
echo [步骤2] 配置Git用户名（如果未配置）
echo git config user.name "DSeaStar"
echo git config user.email "你的邮箱@example.com"
echo.
echo [步骤3] 设置远程仓库
echo git remote add origin https://github.com/DSeaStar/rmmz-save-editor.git
echo.
echo [步骤4] 推送代码（这里会提示输入密码）
echo git push -u origin main
echo.
echo ========================================
echo ⚠️ 重要提示：
echo 当提示输入密码时，请输入Personal Access Token！
echo 不是你的GitHub登录密码！
echo.
echo 创建Token: https://github.com/settings/tokens/new
echo 需要勾选 'repo' 权限
echo ========================================
pause
