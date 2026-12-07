# GitHub'ga joylash va o'zgarish so'rovini bajarish

## 0. Commitlarni o'z ismingizga o'tkazish (bir marta)
Barcha branch va teglardagi muallif nomini o'zgartiradi, sanalar saqlanadi:
```bash
git config user.name "Familiya Ism"
git config user.email "sizning@email.uz"
git filter-branch -f --env-filter '
export GIT_AUTHOR_NAME="$(git config user.name)"
export GIT_AUTHOR_EMAIL="$(git config user.email)"
export GIT_COMMITTER_NAME="$GIT_AUTHOR_NAME"
export GIT_COMMITTER_EMAIL="$GIT_AUTHOR_EMAIL"
' --tag-name-filter cat -- --all
```

## 1. GitHub'ga yuborish
GitHub'da bo'sh `smm-panel` repozitoriy yarating (README qo'shmang), so'ng:
```bash
git remote add origin https://github.com/<login>/smm-panel.git
git push -u origin main feature/post-rejalashtirish feature/analitika --tags
```

## 2. Issue #1 ochish
Issues → New issue. Sarlavha: **Post matni validatsiyasidagi nuqsonlar (TC-05, TC-08)**.
Tavsif: hisobotdagi "O'zgarish so'rovi" bo'limidan nusxa oling. Label: `bug`.

## 3. Tuzatish tarmog'ini yuborish va Pull Request ochish
```bash
git push -u origin fix/1-post-validatsiya
```
GitHub → Pull requests → New → `fix/1-post-validatsiya` → `main`.
Tavsifga `Closes #1` yozing → Create → Merge pull request.

## 4. Lokal main'ni yangilash va v1.0.1 tegini qo'yish
```bash
git switch main
git pull
git tag -a v1.0.1 -m "Tuzatish relizi: post validatsiyasi (#1)"
git push --tags
git log --oneline --graph --all     # skrinshot oling
```

## 5. Skrinshotlar ro'yxati
1. `python -m pytest -v` natijasi (v1.0 da: `git switch --detach v1.0`, 2 ta test o'tmaydi)
2. `python -m pytest -v` natijasi (v1.0.1 da: hammasi o'tadi)
3. `coverage report -m` natijasi
4. `git log --oneline --graph --all`
5. Merge conflict paytidagi `git status` (ixtiyoriy)
6. GitHub: Issue #1, Pull Request, commitlar, teglar sahifalari
7. `cloc`, `radon cc -a` natijalari
