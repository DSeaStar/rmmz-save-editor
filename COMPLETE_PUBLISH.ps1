# 完整发布脚本 - DSeaStar
# 此脚本会引导你完成GitHub仓库创建和代码推送

param(
    [string]$GithubToken = ""  # 可选：如果你有Token可以直接传入
)

$ErrorActionPreference = "Stop"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "RPG Maker Save Editor - 发布助手" -ForegroundColor Cyan
Write-Host "用户名: DSeaStar" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 配置
$RepoName = "rmmz-save-editor"
$Username = "DSeaStar"
$RepoUrl = "https://github.com/$Username/$RepoName"

# 方式1：使用Token自动创建仓库
if ($GithubToken) {
    Write-Host "使用提供的Token创建仓库..." -ForegroundColor Green
    
    try {
        $headers = @{
            "Authorization" = "token $GithubToken"
            "Accept" = "application/vnd.github.v3+json"
        }
        
        $body = @{
            name = $RepoName
            description = "Python tool for editing RPG Maker MZ/MV save files"
            private = $false
            auto_init = $false
        } | ConvertTo-Json
        
        Write-Host "正在创建GitHub仓库..." -ForegroundColor Yellow
        $response = Invoke-RestMethod -Uri "https://api.github.com/user/repos" -Method Post -Headers $headers -Body $body -ContentType "application/json"
        
        Write-Host "✓ 仓库创建成功！" -ForegroundColor Green
        Write-Host "  地址: $($response.html_url)" -ForegroundColor Cyan
        
        Start-Sleep -Seconds 2
        
        # 推送代码
        Write-Host "`n正在推送代码..." -ForegroundColor Yellow
        git remote remove origin 2>$null
        git remote add origin "https://$Username`:$GithubToken@github.com/$Username/$RepoName.git"
        git push -u origin main
        
        Write-Host "`n🎉 发布成功！" -ForegroundColor Green
        Write-Host "  仓库地址: $RepoUrl" -ForegroundColor Cyan
        
        # 恢复远程URL（移除Token）
        git remote set-url origin $RepoUrl
        
        Start-Process $RepoUrl
    }
    catch {
        Write-Host "`n❌ 错误: $_" -ForegroundColor Red
        Write-Host "可能是Token无效或权限不足" -ForegroundColor Yellow
    }
    
    return
}

# 方式2：手动引导
Write-Host "请选择发布方式:" -ForegroundColor Yellow
Write-Host ""
Write-Host "  [1] 我有GitHub Token，自动创建仓库并推送" -ForegroundColor White
Write-Host "  [2] 手动创建仓库，然后自动推送" -ForegroundColor White
Write-Host "  [3] 使用GitHub Desktop (图形界面)" -ForegroundColor White
Write-Host ""

$choice = Read-Host "请输入选项 (1/2/3)"

switch ($choice) {
    "1" {
        Write-Host ""
        $token = Read-Host "请输入GitHub Personal Access Token" -AsSecureString
        $BSTR = [System.Runtime.InteropServices.Marshal]::SecureStringToBSTR($token)
        $plainToken = [System.Runtime.InteropServices.Marshal]::PtrToStringAuto($BSTR)
        
        # 重新运行脚本带Token
        & $PSCommandPath -GithubToken $plainToken
    }
    
    "2" {
        Write-Host ""
        Write-Host "步骤1: 在浏览器中创建GitHub仓库" -ForegroundColor Yellow
        Write-Host "----------------------------------------" -ForegroundColor Gray
        Write-Host "1. 打开仓库创建页面..." -ForegroundColor Green
        
        Start-Process "https://github.com/new?repo_name=rmmz-save-editor&description=Python+tool+for+editing+RPG+Maker+MZ/MV+save+files&visibility=public"
        
        Write-Host ""
        Write-Host "2. 在打开的页面中:" -ForegroundColor White
        Write-Host "   - Repository name: rmmz-save-editor" -ForegroundColor Cyan
        Write-Host "   - Description: Python tool for editing RPG Maker MZ/MV save files" -ForegroundColor Cyan
        Write-Host "   - 选择 Public" -ForegroundColor Cyan
        Write-Host "   - ❌ 不要勾选 'Add a README file'" -ForegroundColor Red
        Write-Host "   - ❌ 不要勾选 'Add .gitignore'" -ForegroundColor Red
        Write-Host "   - ❌ 不要勾选 'Choose a license'" -ForegroundColor Red
        Write-Host "   - 点击 'Create repository'" -ForegroundColor Green
        
        Read-Host "`n按回车键继续 (创建完成后)..."
        
        Write-Host ""
        Write-Host "步骤2: 推送代码" -ForegroundColor Yellow
        Write-Host "----------------------------------------" -ForegroundColor Gray
        
        git remote remove origin 2>$null
        git remote add origin $RepoUrl
        
        Write-Host "正在推送代码到GitHub..." -ForegroundColor Green
        git push -u origin main 2>&1
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host ""
            Write-Host "🎉 发布成功！" -ForegroundColor Green
            Write-Host "  仓库地址: $RepoUrl" -ForegroundColor Cyan
            
            $open = Read-Host "`n是否在浏览器中打开仓库? (y/n)"
            if ($open -eq 'y') {
                Start-Process $RepoUrl
            }
        } else {
            Write-Host ""
            Write-Host "❌ 推送失败，可能需要身份验证" -ForegroundColor Red
            Write-Host "尝试使用Token方式 (选项1) 或GitHub Desktop (选项3)" -ForegroundColor Yellow
        }
    }
    
    "3" {
        Write-Host ""
        Write-Host "使用GitHub Desktop发布:" -ForegroundColor Yellow
        Write-Host "----------------------------------------" -ForegroundColor Gray
        Write-Host "1. 下载并安装GitHub Desktop:" -ForegroundColor White
        Write-Host "   https://desktop.github.com/" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "2. 登录你的GitHub账号 (DSeaStar)" -ForegroundColor White
        Write-Host ""
        Write-Host "3. 点击 File → Add local repository" -ForegroundColor White
        Write-Host "   选择目录: C:\Users\Sea_Star\github\rmmz-save-editor" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "4. 点击 'Publish repository'" -ForegroundColor White
        Write-Host "   - Name: rmmz-save-editor" -ForegroundColor Cyan
        Write-Host "   - Description: Python tool for editing RPG Maker MZ/MV save files" -ForegroundColor Cyan
        Write-Host "   - 保持 'Keep this code private' 未勾选" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "5. 点击 'Publish repository' 完成发布" -ForegroundColor Green
        
        $open = Read-Host "`n是否打开GitHub Desktop下载页面? (y/n)"
        if ($open -eq 'y') {
            Start-Process "https://desktop.github.com/"
        }
    }
    
    default {
        Write-Host "无效的选项，请重新运行脚本" -ForegroundColor Red
    }
}
