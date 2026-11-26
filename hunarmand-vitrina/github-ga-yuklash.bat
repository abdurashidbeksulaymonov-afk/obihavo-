@echo off
chcp 65001 >nul
title GitHub'ga Yuklash Yordamchisi
echo ======================================================================
echo    🗡 SHAHRIXON VA ANDIJON HUNARMANDLARI VITRINASINI GITHUBGA YUKLASH
echo ======================================================================
echo.
echo Loyihangiz Git uchun 100%% tayyorlandi va barcha fayllar commit qilindi!
echo.
echo GitHub saytida (https://github.com/new) yangi bo'sh repozitoriy yarating
echo va uning HTTPS havolasini nusxalang.
echo (Masalan: https://github.com/sizning_username/hunarmand-vitrina.git)
echo.
set /p REPO_URL="GitHub Repozitoriy havolasini kiriting (yoki tashlang): "

if "%REPO_URL%"=="" (
    echo.
    echo Havola kiritilmadi. Bekor qilindi.
    pause
    exit /b
)

cd /d "%~dp0"

git remote remove origin 2>nul
git remote add origin %REPO_URL%
git branch -M main

echo.
echo GitHub'ga yuklanmoqda... (Git tizimi brauzer orqali ruxsat so'rashi mumkin)
git push -u origin main

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ======================================================================
    echo 🎉 TABRIKLAYMIZ! Loyiha GitHub'ga muvaffaqiyatli yuklandi!
    echo ======================================================================
) else (
    echo.
    echo ❌ Yuklashda xatolik yuz berdi. Internetni va GitHub ruxsatlarini tekshiring.
)

echo.
pause
