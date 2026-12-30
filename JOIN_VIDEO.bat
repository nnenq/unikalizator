@echo off
cd /d "%~dp0"
copy /b execution.mp4.part00+execution.mp4.part01+execution.mp4.part02+execution.mp4.part03+execution.mp4.part04 execution.mp4
echo Done: execution.mp4
pause
