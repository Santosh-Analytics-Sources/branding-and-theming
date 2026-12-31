@echo off
setlocal
title Back up the Superset database
rem Double-click this file. It saves a copy of the Superset database
rem (dashboards, charts, users) in your user folder, under SupersetBackups.

docker exec superset_db true >nul 2>&1
if errorlevel 1 (
  echo The superset_db container is not running. Start Superset in Docker Desktop, then try again.
  goto :fail
)

for /f %%A in ('powershell -NoProfile -Command "Get-Date -Format yyyy-MM-dd_HHmmss"') do set "STAMP=%%A"
set "TARGET=%USERPROFILE%\SupersetBackups"
if not exist "%TARGET%" mkdir "%TARGET%"
set "OUT=%TARGET%\superset_%STAMP%.dump"

echo Saving the backup...
docker exec superset_db sh -c "pg_dump -U $POSTGRES_USER -Fc -f /tmp/superset.dump $POSTGRES_DB"
if errorlevel 1 goto :fail
docker cp superset_db:/tmp/superset.dump "%OUT%" >nul 2>&1
if errorlevel 1 goto :fail
docker exec superset_db rm -f /tmp/superset.dump

echo.
echo Backup saved: %OUT%
echo Keep it private. It contains user accounts and saved connections.
if not "%~1"=="/nopause" (
  explorer "%TARGET%"
  pause
)
exit /b 0

:fail
echo.
echo The backup did not finish.
if not "%~1"=="/nopause" pause
exit /b 1
