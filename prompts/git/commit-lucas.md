git status && \
git add . && \
git status && \
git commit -m "< aqui vc coloca um ocmentário adequado em nome de Lucas Faria >" && \
git pull --rebase origin main && \
git push origin main
OBSERVAÇÃO: Nunca abra branch nova 

---
depois faça:
---

git status
git branch
git switch main
git fetch origin
git pull --ff-only origin main
git status
