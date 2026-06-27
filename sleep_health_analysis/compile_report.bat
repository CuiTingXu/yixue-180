@echo off
echo 正在编译LaTeX报告...
echo.

REM 编译LaTeX报告
pdflatex -include-directory=build -output-directory=build diabetes_prediction_report.tex

if errorlevel 1 (
    echo 编译过程中出现错误
    pause
    exit /b 1
)

echo.
echo 第一次编译完成

REM 编译参考文献
bibtex build/diabetes_prediction_report.aux

if errorlevel 1 (
    echo 参考文献编译出现错误，继续...
) else (
    echo 参考文献编译完成
)

echo.
echo 正在进行第二次编译以整合参考文献信息...

REM 第二次编译，整合参考文献信息
pdflatex -include-directory=build -output-directory=build diabetes_prediction_report.tex

if errorlevel 1 (
    echo 第二次编译出现错误
    pause
    exit /b 1
)

echo.
echo 正在进行第三次编译以确保所有交叉引用正确...

REM 第三次编译，确保所有交叉引用正确
pdflatex -include-directory=build -output-directory=build diabetes_prediction_report.tex

if errorlevel 1 (
    echo 第三次编译出现错误
    pause
    exit /b 1
)

echo.
echo LaTeX报告已成功编译完成！
echo 输出文件：build/diabetes_prediction_report.pdf
echo.

pause