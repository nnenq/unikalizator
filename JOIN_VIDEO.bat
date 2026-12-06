@echo off
cd /d "%~dp0"
copy /b day_out.mp4.part00+day_out.mp4.part01+day_out.mp4.part02+day_out.mp4.part03 day_out.mp4
echo Done: day_out.mp4
pause
