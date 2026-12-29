@echo off
cd /d "%~dp0"
copy /b released.mp4.part00+released.mp4.part01+released.mp4.part02+released.mp4.part03+released.mp4.part04 released.mp4
echo Done: released.mp4
pause
