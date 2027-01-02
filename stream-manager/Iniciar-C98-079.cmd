@echo off
setlocal DisableDelayedExpansion
title Cualquiera98 - Stream Manager 0.7.9
node.exe "%~dp0C98-Twitch-079.cjs" --test
if errorlevel 1 (
 pause
 exit /b 1
)
echo P abre el panel. M inicia minimizado sin navegador.
choice /C PM /T 6 /D P /M "Inicio"
if errorlevel 2 (
 start "C98 Stream Manager 0.7.9" /min node.exe "%~dp0C98-Twitch-079.cjs"
 exit /b
)
node.exe "%~dp0C98-Twitch-079.cjs" --open
if errorlevel 1 pause
