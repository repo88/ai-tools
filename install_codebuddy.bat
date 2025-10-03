@echo off
echo ===============================================
echo CodeBuddy 命令行工具安装程序
echo ===============================================
echo.

:: 检查是否以管理员权限运行
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo 请以管理员权限运行此安装程序！
    echo 右键点击 -> 以管理员身份运行
    pause
    exit /b 1
)

echo 正在安装CodeBuddy命令行工具...

:: 创建CodeBuddy工具目录
set "TOOL_DIR=%ProgramFiles%\CodeBuddy"
if not exist "%TOOL_DIR%" (
    mkdir "%TOOL_DIR%"
    echo 创建目录: %TOOL_DIR%
)

:: 复制CMD文件
copy "codebuddy.cmd" "%TOOL_DIR%\codebuddy.cmd" >nul
echo 复制命令行工具...

:: 创建批处理文件用于全局调用
echo @echo off > "%TOOL_DIR%\codebuddy.bat"
echo "%TOOL_DIR%\codebuddy.cmd" %%* >> "%TOOL_DIR%\codebuddy.bat"

:: 添加到系统PATH
setx PATH "%TOOL_DIR%;%PATH%" /M >nul
echo 添加到系统PATH...

echo.
echo ===============================================
echo 安装完成！
echo ===============================================
echo.
echo 使用方法:
echo   codebuddy help     - 显示帮助信息
echo   codebuddy version  - 显示版本信息
echo   codebuddy start    - 启动CodeBuddy服务
echo.
echo 注意: 可能需要重新启动命令行窗口才能使PATH生效
echo.
pause