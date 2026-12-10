mkdir upload_repo && cp xxx*.so upload_repo/ && echo "import xxx" > upload_repo/run.py
cd upload_repo
git init
git add .
git commit -m "upload compiled module"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
