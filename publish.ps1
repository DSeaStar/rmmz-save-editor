# 一键发布脚本
# 使用方法: .\publish.ps1 -Username "你的GitHub用户名"

param(
    [Parameter(Mandatory=$true)]
    [string]$Username,
    
    [string]$RepoName = "rmmz-save-editor"
)

$remoteUrl = "https://github.com/$Username/$RepoName.git"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "RPG Maker MZ/MV Save Editor 发布工具" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 检查git
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Host "错误: 未安装Git!" -ForegroundColor Red
    Write-Host "请从 https://git-scm.com/download/win 下载安装"
    exit 1
}

# 配置远程仓库
Write-Host "配置远程仓库: $remoteUrl" -ForegroundColor Yellow
git remote remove origin 2>$null
git remote add origin $remoteUrl

# 重命名分支
git branch -M main

# 推送
Write-Host ""
Write-Host "正在推送到GitHub..." -ForegroundColor Green
Write-Host "如果提示输入密码，请输入GitHub Personal Access Token" -ForegroundColor Yellow
git push -u origin main

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "✅ 发布成功!" -ForegroundColor Green
    Write-Host ""
    Write-Host "仓库地址: https://github.com/$Username/$RepoName" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "接下来你可以:"
    Write-Host "  1. 访问上述链接查看仓库"
    Write-Host "  2. 点击 'Releases' 创建发布版本"
    Write-Host "  3. 分享链接给其他人"
} else {
    Write-Host ""
    Write-Host "❌ 推送失败，请检查:" -ForegroundColor Red
    Write-Host "  1. GitHub仓库是否已创建"
    Write-Host "  2. 用户名是否正确"
    Write-Host "  3. 是否有推送权限"
    Write-Host ""
    Write-Host "手动创建仓库步骤:" -ForegroundColor Yellow
    Write-Host "  1. 访问 https://github.com/new"
    Write-Host "  2. Repository name 填写: $RepoName"
    Write-Host "  3. 不要勾选任何初始化选项"
    Write-Host "  4. 点击 Create repository"
    Write-Host "  5. 重新运行此脚本"
}
