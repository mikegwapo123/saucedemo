@echo off
setlocal

set "PROJECT_ROOT=%~dp0"
set "PYTHON=%PROJECT_ROOT%.venv\Scripts\python.exe"

if not exist "%PYTHON%" (
    echo Project virtual environment not found:
    echo %PYTHON%
    echo.
    echo Create it from the project root with:
    echo py -3 -m venv .venv
    pause
    exit /b 1
)

cd /d "%PROJECT_ROOT%"
set "HEADLESS=0"
"%PYTHON%" -m pytest -c "%PROJECT_ROOT%pytest.ini" %*
set "RESULT=%ERRORLEVEL%"

echo.
if "%RESULT%"=="0" (
    echo All SauceDemo tests passed.
) else (
    echo The test run failed. Review the output and TEST_REPORTS.
)

pause
exit /b %RESULT%
