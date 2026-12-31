@echo off
setlocal
title Apply Superset branding
rem Double-click this file. It recreates the Superset containers so they pick up
rem new shared folders. Dashboards are not touched: they live in the database.

docker info >nul 2>&1
if errorlevel 1 (
  echo Docker is not running. Open Docker Desktop, wait until it is ready, then try again.
  goto :fail
)

rem Find the compose files and project name this Superset was started with.
set "FILES="
set "PROJECT="
set "FOLDER="
for /f "usebackq delims=" %%A in (`docker inspect superset_app --format "{{index .Config.Labels \"com.docker.compose.project.config_files\"}}" 2^>nul`) do set "FILES=%%A"
for /f "usebackq delims=" %%A in (`docker inspect superset_app --format "{{index .Config.Labels \"com.docker.compose.project\"}}" 2^>nul`) do set "PROJECT=%%A"
for /f "usebackq delims=" %%A in (`docker inspect superset_app --format "{{index .Config.Labels \"com.docker.compose.project.working_dir\"}}" 2^>nul`) do set "FOLDER=%%A"
if not defined FILES (
  echo Could not find a container named superset_app. Start Superset once, then try again.
  goto :fail
)

rem Add the override file if Superset was first started without one.
set "OVERRIDE=%FOLDER%\docker-compose.override.yml"
if exist "%OVERRIDE%" (
  echo "%FILES%" | find /i "docker-compose.override.yml" >nul || set "FILES=%FILES%,%OVERRIDE%"
)
set "ARGS=-f "%FILES:,=" -f "%""

echo Superset folder: %FOLDER%
echo.
echo [1/3] Checking the compose files...
docker compose -p %PROJECT% --project-directory "%FOLDER%" %ARGS% config --quiet
if errorlevel 1 (
  echo.
  echo There is a mistake in docker-compose.override.yml. Check the spacing. Nothing was changed.
  goto :fail
)

echo [2/3] Recreating Superset...
docker compose -p %PROJECT% --project-directory "%FOLDER%" %ARGS% up -d --no-deps --no-build --force-recreate superset superset-worker
if errorlevel 1 goto :fail

echo [3/3] Waiting for Superset to be ready...
for /l %%I in (1,1,60) do (
  curl.exe -s -f -o nul http://localhost:8088/health && goto :ready
  ping -n 3 127.0.0.1 >nul
)
echo Superset did not start in time. In Docker Desktop, open superset_app and read the Logs tab.
goto :fail

:ready
echo.
echo Done. Open http://localhost:8088 and press Ctrl + Shift + R.
if not "%~1"=="/nopause" pause
exit /b 0

:fail
echo.
if not "%~1"=="/nopause" pause
exit /b 1
