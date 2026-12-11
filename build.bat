@echo off
title Insectrix Builder

cd /d "%~dp0"

echo.
echo ================================
echo       BUILDING INSECTRIX
echo ================================
echo.

if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist Isectrix.spec del Isectrix.spec

python -m PyInstaller ^
    --noconfirm ^
    --onedir ^
    --windowed ^
    --contents-directory "." ^
    --name Insectrix ^
    --add-data "assets;assets" ^
    --add-data "data;data" ^
    --add-data "dictionaries;dictionaries" ^
    --add-data "sounds;sounds" ^
    --add-data "data.json;." ^
    main.py

echo.
echo ================================
echo          BUILD FINISHED
echo ================================
echo.

if exist "dist\Insectrix\Insectrix.exe" (
    echo SUCCESS! Your game was built.
    echo Location: dist\Insectrix\
) else (
    echo BUILD FAILED! Check the errors above.
)

pause