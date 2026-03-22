# 发布脚本 - 为 DSeaStar 定制
# 运行前请确保：1. 已在GitHub创建仓库  2. 有Personal Access Token

param(
    [string]$Token = ""  # 可选：直接传入Token
)

$ErrorActionPreference = "Stop"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "RPG Maker MZ/MV Save Editor 发布工具" -ForegroundColor Cyan
Write-Host "发布用户: DSeaStar" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 检查Git
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Host "❌ 未安装Git!" -ForegroundColor Red
    Write-Host "请从 https://git-scm.com/download/win 下载安装"
    exit 1
}

# 设置远程仓库（已预设为DSeaStar）
$repoUrl = "https://github.com/DSeaStar/rmmz-save-editor.git"
git remote remove origin 2>$null
git remote add origin $repoUrl
Write-Host "✓ 远程仓库已设置: $repoUrl" -ForegroundColor Green

# 检查仓库是否存在
Write-Host ""
Write-Host "检查GitHub仓库是否存在..." -ForegroundColor Yellow
Write-Host "如果仓库不存在，请先访问以下链接创建：" -ForegroundColor Yellow
Write-Host "https://github.com/new?repo_name=rmmz-save-editor" -ForegroundColor Cyan
Write-Host ""

$continue = Read-Host "是否已创建GitHub仓库? (y/n)"
if ($continue -ne 'y') {
    Write-Host "请先创建仓库后再运行此脚本" -ForegroundColor Yellow
    Start-Process "https://github.com/new?repo_name=rmmz-save-editor"
    exit 0
}

# 准备推送
git branch -M main
Write-Host ""
Write-Host "准备推送到GitHub..." -ForegroundColor Green

# 推送
if ($Token) {
    # 使用Token认证
    $repoUrlWithAuth = "https://DSeaStar:$Token@github.com/DSeaStar/rmmz-save-editor.git"
    git remote set-url origin $repoUrlWithAuth
    git push -u origin main
} else {
    # 交互式推送
    Write-Host ""
    Write-Host "提示：当提示输入密码时，请输入GitHub Personal Access Token" -ForegroundColor Yellow
    Write-Host "（不是你的GitHub登录密码！）" -ForegroundColor Red
    Write-Host ""
    Write-Host "如果没有Token，请访问:" -ForegroundColor Yellow
    Write-Host "https://github.com/settings/tokens/new" -ForegroundColor Cyan
    Write-Host "勾选 'repo' 权限后生成Token" -ForegroundColor Yellow
    Write-Host ""
    
    git push -u origin main
}

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "🎉 发布成功!" -ForegroundColor Green
    Write-Host ""
    Write-Host "仓库地址:" -ForegroundColor Cyan
    Write-Host "  https://github.com/DSeaStar/rmmz-save-editor" -ForegroundColor White
    Write-Host ""
    Write-Host "接下来你可以:" -ForegroundColor Green
    Write-Host "  1. 访问上面的链接查看仓库" -ForegroundColor White
    Write-Host "  2. 点击 'Releases' 创建发布版本" -ForegroundColor White
    Write-Host "  3. 分享链接给其他人使用" -ForegroundColor White
    
    # 可选：自动打开浏览器
    $openBrowser = Read-Host "`n是否在浏览器中打开仓库? (y/n)"
    if ($openBrowser -eq 'y') {
        Start-Process "https://github.com/DSeaStar/rmmz-save-editor"
    }
} else {
    Write-Host ""
    Write-Host "❌ 推送失败" -ForegroundColor Red
    Write-Host ""
    Write-Host "常见原因:" -ForegroundColor Yellow
    Write-Host "  1. GitHub仓库未创建" -ForegroundColor White
    Write-Host "  2. Token无效或权限不足" -ForegroundColor White
    Write-Host "  3. 网络连接问题" -ForegroundColor White
    Write-Host ""
    Write-Host "解决方法:" -ForegroundColor Yellow
    Write-Host "  - 确认仓库已创建: https://github.com/DSeaStar/rmmz-save-editor" -ForegroundColor White
    Write-Host "  - 检查Token权限: 需要勾选 'repo'" -ForegroundColor White
    Write-Host "  - 使用GitHub Desktop作为替代方案" -ForegroundColor White
}
