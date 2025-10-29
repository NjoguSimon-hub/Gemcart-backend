@echo off
echo Pushing to collaborative repository branch...

git remote remove origin 2>nul
git remote add origin https://github.com/NjoguSimon-hub/Gemcart-backend.git
git fetch origin
git checkout -b image-uploads,-Orders,-and-checkers
git push -u origin image-uploads,-Orders,-and-checkers --force

echo Done!
pause