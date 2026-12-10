mkdir upload_repo && cp xxx*.so upload_repo/ && echo "import xxx" > upload_repo/run.py
cd upload_repo
git init
git add .
git commit -m "upload compiled module"
git branch -M main
git remote add origin https://github.com/bishobiswass3-oss/Dip.py/blob/main/xxx.cpython-314-aarch64-linux-android.so
git push -u origin main
