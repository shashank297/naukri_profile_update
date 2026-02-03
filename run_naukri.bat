@echo off

REM Change to project directory
cd /d C:\Python_project\naukri_profile_update

REM Run using venv python directly (NO activate)
C:\Python_project\naukri_profile_update\venv\python.exe main.py >> logs\naukri_run.log 2>&1
