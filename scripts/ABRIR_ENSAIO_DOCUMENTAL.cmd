@echo off
setlocal
if not exist "%~dp0..\dist\arquivos-base\SAFEVISION_V03_PLANTAS_2D.pdf" (
  echo A distribuicao com arquivos-base ainda precisa ser gerada.
  pause
  exit /b 1
)
set "SAFEVISION_PYTHON=%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
if exist "%SAFEVISION_PYTHON%" goto serve
where py.exe >nul 2>nul
if errorlevel 1 (
  echo Python nao encontrado no Codex nem pelo lancador py.exe.
  pause
  exit /b 1
)
set "SAFEVISION_PYTHON=py.exe"
:serve
echo Mantenha esta janela aberta durante o ensaio.
echo Abra http://127.0.0.1:4181/#aurea no navegador.
"%SAFEVISION_PYTHON%" "%~dp0servir-demonstracao.py"
if errorlevel 1 pause
