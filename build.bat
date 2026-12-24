@echo off
setlocal EnableExtensions

rem Rebuild and sign the decoded APK in apktool_out.
rem Usage: build.bat

cd /d "%~dp0"
set "APP_DIR=%CD%"

rem ---- Configuration ----
set "APK_DIR=%APP_DIR%\apktool_out"
set "OUT_DIR=%APP_DIR%\dist"
set "OUT_NAME=SECURE_X_CHEATS_By_CIPHER144HZ.apk"
set "STAGE_DIR=%APP_DIR%\build"
set "APKTOOL_JAR=%APP_DIR%\tools\apktool.jar"
set "FRAME_DIR=%APP_DIR%\tools\framework"
if not defined KEYSTORE set "KEYSTORE=%APP_DIR%\keystore\rebuilt.keystore"
if not defined KEY_ALIAS set "KEY_ALIAS=androiddebugkey"
if not defined KEY_PASS set "KEY_PASS=android"

echo ============================================
echo  Rebuilding SECURE X CHEATS APK
echo ============================================

if not exist "%APK_DIR%\apktool.yml" (
    echo [ERROR] Missing "%APK_DIR%\apktool.yml".
    goto :fail
)
if not exist "%APKTOOL_JAR%" (
    echo [ERROR] apktool jar not found: "%APKTOOL_JAR%"
    goto :fail
)
if not exist "%FRAME_DIR%\1.apk" (
    echo [ERROR] framework file not found: "%FRAME_DIR%\1.apk"
    goto :fail
)

rem ---- Locate a Java runtime ----
set "ORIG_JAVA_HOME=%JAVA_HOME%"
set "JAVA_HOME="
set "JAVA_EXE="
if defined ORIG_JAVA_HOME call :try_jdk "%ORIG_JAVA_HOME%"
if not defined JAVA_EXE call :try_jdk "C:\Program Files\Android\jdk\jdk-8.0.302.8-hotspot\jdk8u302-b08"
if not defined JAVA_EXE call :try_jdk "C:\Program Files\Android\jdk\jdk-8.0.302.8-hotspot"
for /d %%D in ("C:\Program Files\Java\jdk*") do call :try_jdk "%%~fD"
for /d %%D in ("C:\Program Files\Eclipse Adoptium\jdk*") do call :try_jdk "%%~fD"
for /d %%D in ("C:\Program Files\Microsoft\jdk*") do call :try_jdk "%%~fD"
for /d %%D in ("C:\Program Files\Zulu\zulu*") do call :try_jdk "%%~fD"
for /d %%D in ("C:\Program Files\BellSoft\LibericaJDK*") do call :try_jdk "%%~fD"
if not defined JAVA_EXE (
    for /f "delims=" %%J in ('where java.exe 2^>nul') do if not defined JAVA_EXE set "JAVA_EXE=%%~fJ"
)
if not defined JAVA_EXE (
    echo [ERROR] Java not found. Install a JDK or set JAVA_HOME.
    goto :fail
)

set "KEYTOOL="
if defined JAVA_HOME if exist "%JAVA_HOME%\bin\keytool.exe" set "KEYTOOL=%JAVA_HOME%\bin\keytool.exe"
if not defined KEYTOOL (
    for /f "delims=" %%K in ('where keytool.exe 2^>nul') do if not defined KEYTOOL set "KEYTOOL=%%~fK"
)

rem ---- Locate Android build-tools ----
set "BT_DIR="
if defined ANDROID_BUILD_TOOLS call :try_bt_dir "%ANDROID_BUILD_TOOLS%"
if not defined BT_DIR call :try_sdk "%ANDROID_HOME%"
if not defined BT_DIR call :try_sdk "%ANDROID_SDK_ROOT%"
if not defined BT_DIR call :try_sdk "%LOCALAPPDATA%\Android\Sdk"
if not defined BT_DIR call :try_sdk "C:\Program Files (x86)\Android\android-sdk"
if not defined BT_DIR call :try_sdk "C:\Program Files\Android\android-sdk"
if not defined BT_DIR call :try_sdk "C:\Android\android-sdk"
if not defined BT_DIR call :try_sdk "%USERPROFILE%\AppData\Local\Android\Sdk"
if not defined BT_DIR (
    for /f "delims=" %%A in ('where apksigner.bat 2^>nul') do call :try_bt_dir "%%~dpA"
)
if not defined BT_DIR (
    echo [ERROR] Android build-tools with apksigner and zipalign not found.
    echo         Set ANDROID_BUILD_TOOLS to your build-tools folder.
    goto :fail
)

echo  Java:         %JAVA_EXE%
echo  Build-tools:  %BT_DIR%
echo.

set "FINAL_APK=%OUT_DIR%\%OUT_NAME%"
set "UNSIGNED_APK=%STAGE_DIR%\unsigned.apk"
set "ALIGNED_APK=%STAGE_DIR%\aligned.apk"
if not exist "%STAGE_DIR%" mkdir "%STAGE_DIR%"
if not exist "%OUT_DIR%" mkdir "%OUT_DIR%"

if exist "%KEYSTORE%" goto :keystore_ready
if not defined KEYTOOL (
    echo [ERROR] keytool not found. Install a JDK or set JAVA_HOME.
    goto :fail
)
for %%K in ("%KEYSTORE%") do set "KEYSTORE_DIR=%%~dpK"
if "%KEYSTORE_DIR:~-1%"=="\" set "KEYSTORE_DIR=%KEYSTORE_DIR:~0,-1%"
if not exist "%KEYSTORE_DIR%" mkdir "%KEYSTORE_DIR%"
echo Creating signing keystore...
"%KEYTOOL%" -genkeypair -keystore "%KEYSTORE%" -storetype PKCS12 -storepass "%KEY_PASS%" -keypass "%KEY_PASS%" -alias "%KEY_ALIAS%" -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Android Debug,O=Android,C=US"
if errorlevel 1 (
    echo [ERROR] Failed to create keystore.
    goto :fail
)
:keystore_ready

echo [1/4] Building APK with apktool...
"%JAVA_EXE%" -Xmx2g -jar "%APKTOOL_JAR%" b "%APK_DIR%" -o "%UNSIGNED_APK%" -p "%FRAME_DIR%"
if errorlevel 1 (
    echo [ERROR] apktool build failed.
    goto :fail
)

echo [2/4] Aligning APK with zipalign...
"%BT_DIR%\zipalign.exe" -f -p 4 "%UNSIGNED_APK%" "%ALIGNED_APK%"
if errorlevel 1 (
    echo [ERROR] zipalign failed.
    goto :fail
)

echo [3/4] Signing APK with apksigner...
call "%BT_DIR%\apksigner.bat" sign --ks "%KEYSTORE%" --ks-key-alias "%KEY_ALIAS%" --ks-pass "pass:%KEY_PASS%" --key-pass "pass:%KEY_PASS%" --out "%FINAL_APK%" "%ALIGNED_APK%"
if errorlevel 1 (
    echo [ERROR] apksigner failed.
    goto :fail
)

echo [4/4] Verifying APK signature...
call "%BT_DIR%\apksigner.bat" verify --verbose "%FINAL_APK%"
if errorlevel 1 (
    echo [ERROR] APK signature verification failed.
    goto :fail
)

del /f /q "%UNSIGNED_APK%" "%ALIGNED_APK%" >nul 2>nul

echo.
echo [OK] Rebuilt APK: "%FINAL_APK%"
for %%A in ("%FINAL_APK%") do echo      Size: %%~zA bytes
exit /b 0

:fail
echo.
echo Build failed.
exit /b 1

:try_jdk
if defined JAVA_EXE exit /b 0
if "%~1"=="" exit /b 0
for %%I in ("%~1") do set "JDK_CAND=%%~fI"
if not exist "%JDK_CAND%\bin\java.exe" exit /b 0
set "JAVA_HOME=%JDK_CAND%"
set "JAVA_EXE=%JDK_CAND%\bin\java.exe"
exit /b 0

:try_bt_dir
if defined BT_DIR exit /b 0
if "%~1"=="" exit /b 0
if not exist "%~1\apksigner.bat" exit /b 0
if not exist "%~1\zipalign.exe" exit /b 0
for %%I in ("%~1") do set "BT_DIR=%%~fI"
exit /b 0

:try_sdk
if defined BT_DIR exit /b 0
if "%~1"=="" exit /b 0
if not exist "%~1\build-tools" exit /b 0
if exist "%~1\build-tools\35.0.0\apksigner.bat" if exist "%~1\build-tools\35.0.0\zipalign.exe" call :try_bt_dir "%~1\build-tools\35.0.0"
if defined BT_DIR exit /b 0
for /f "delims=" %%V in ('dir /b /ad /o-n "%~1\build-tools" 2^>nul') do call :try_bt_dir "%~1\build-tools\%%V"
exit /b 0
