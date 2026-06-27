@echo off
setlocal

REM LaTeX to PDF编译脚本
REM 用于将diabetes_prediction_report.tex编译为PDF

echo 正在编译LaTeX文档为PDF...

REM 检查是否存在tex文件
if not exist "diabetes_prediction_report.tex" (
    echo 错误: 找不到LaTeX源文件
    pause
    exit /b 1
)

REM 检查是否存在IEEEtran.cls文件
if not exist "IEEEtran.cls" (
    if exist "..\IEEE-conference-template-062824\IEEEtran.cls" (
        copy "..\IEEE-conference-template-062824\IEEEtran.cls" .
        echo 已复制IEEEtran.cls模板文件
    ) else (
        echo 警告: 找不到IEEEtran.cls模板文件
        echo 请确保IEEE-conference-template-062824文件夹存在于上级目录中
    )
)

REM 检查可视化文件是否存在
echo 检查可视化文件...
if not exist "visualizations\roc_curves.png" (
    echo 警告: 找不到 visualizations\roc_curves.png
)
if not exist "visualizations\model_performance_comparison.png" (
    echo 警告: 找不到 visualizations\model_performance_comparison.png
)
if not exist "visualizations\feature_importance.png" (
    echo 警告: 找不到 visualizations\feature_importance.png
)
if not exist "visualizations\diabetes_features_comparison.png" (
    echo 警告: 找不到 visualizations\diabetes_features_comparison.png
)
if not exist "visualizations\correlation_heatmap.png" (
    echo 警告: 找不到 visualizations\correlation_heatmap.png
)
if not exist "visualizations\age_bmi_diabetes_heatmap.png" (
    echo 警告: 找不到 visualizations\age_bmi_diabetes_heatmap.png
)
if not exist "visualizations\confusion_matrix.png" (
    echo 警告: 找不到 visualizations\confusion_matrix.png
)
if not exist "visualizations\comprehensive_dashboard.png" (
    echo 警告: 找不到 visualizations\comprehensive_dashboard.png
)
if not exist "visualizations\diabetes_distribution.png" (
    echo 警告: 找不到 visualizations\diabetes_distribution.png
)

REM 编译LaTeX文档
echo.
echo 正在运行pdflatex...
pdflatex -interaction=nonstopmode diabetes_prediction_report.tex

if errorlevel 1 (
    echo 警告: 第一次编译可能未成功，继续进行第二次编译以生成交叉引用
)

REM 再次编译以正确生成交叉引用和目录
echo 正在重新编译以生成交叉引用...
pdflatex -interaction=nonstopmode diabetes_prediction_report.tex

echo.
echo 编译完成！
echo 生成的PDF文件: diabetes_prediction_report.pdf
echo.

REM 检查PDF是否生成成功
if exist "diabetes_prediction_report.pdf" (
    echo.
    echo *************************************************
    echo PDF文件已成功生成
    echo 文件位置: %cd%\diabetes_prediction_report.pdf
    echo *************************************************
    echo.
    
    REM 询问用户是否要打开PDF
    set /p openpdf="是否要打开生成的PDF文件? (y/n): "
    if /i "%openpdf%"=="y" (
        start diabetes_prediction_report.pdf
    )
) else (
    echo.
    echo *************************************************
    echo 错误: PDF文件生成失败
    echo 请确保系统已安装LaTeX发行版（如MiKTeX或TeX Live）
    echo *************************************************
)

pause