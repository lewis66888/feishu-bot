@echo off
chcp 65001 >nul
echo ========================================
echo   飞书机器人 - 启动中...
echo ========================================
echo.

REM 检查配置文件
if not exist config.py (
    echo [错误] 未找到 config.py，请先运行 setup.bat 配置
    echo.
    echo 运行 setup.bat 创建配置文件
    echo.
    pause
    exit /b 1
)

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

echo [1/2] 检查依赖...
pip show flask >nul 2>&1
if errorlevel 1 (
    echo 依赖未安装，正在安装...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [错误] 依赖安装失败
        pause
        exit /b 1
    )
) else (
    echo 依赖已安装
)

echo.
echo [2/2] 启动服务器...
echo.
echo 服务器地址: http://localhost:5000
echo 健康检查: http://localhost:5000/health
echo.
echo 按 Ctrl+C 停止服务器
echo ========================================
echo.

python app.py
