@echo off
chcp 65001 >nul
echo ========================================
echo   飞书机器人 - 快速配置
echo ========================================
echo.

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

echo [1/4] 检查依赖...
pip install -r requirements.txt
if errorlevel 1 (
    echo [错误] 依赖安装失败
    pause
    exit /b 1
)

echo.
echo [2/4] 配置飞书应用信息...
echo 请打开 config.example.py 进行配置
echo.
start notepad config.example.py

echo.
echo [3/4] 创建配置文件...
copy config.example.py config.py
echo 已创建 config.py，请填写飞书应用信息

echo.
echo [4/4] 安装说明...
echo ========================================
echo 配置完成后，请参考 SETUP.md 进行部署
echo ========================================
echo.
pause
