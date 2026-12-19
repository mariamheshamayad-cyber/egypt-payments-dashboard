# Git and GitHub steps (from the lecture)

Run these in the VS Code terminal (Git Bash). Replace `<your-username>` with your GitHub username.

## 0. One-time setup

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## 1. Get the project on GitHub

Create an empty repository on github.com named `egypt-payments-dashboard`, then:

```bash
cd egypt-payments-dashboard
git init
git branch -M main
git add .
git commit -m "chore: initial commit with dataset, script and dashboard"
git remote add origin https://github.com/<your-username>/egypt-payments-dashboard.git
git push -u origin main
```

(If you start from an existing repo instead: `git clone <repo-url>`.)

## 2. The team workflow loop (six steps)

```bash
# 1. Sync
git pull origin main

# 2. Branch (never commit directly to main)
git checkout -b feature/add-city-chart

# 3. Code and commit (small commits, clear messages)
git status
git add dashboard_template.html
git commit -m "feat: add volume by city chart"

# 4. Push your branch
git push origin feature/add-city-chart
```

5. On GitHub: open a **Pull Request** from `feature/add-city-chart` into `main`.
6. A teammate reviews and approves, then merges it.

After the merge:

```bash
git checkout main
git pull origin main
```

## 3. Merge conflict (if it happens)

1. Open the conflicted file in VS Code and find `<<<<<<<`, `=======`, `>>>>>>>`.
2. Keep the correct code and delete the marker lines.
3. Then:

```bash
git add .
git commit -m "fix: resolve merge conflict in dashboard_template.html"
git push
```

## Rules

- `.gitignore` from day one (already included).
- Meaningful commit messages, not "update".
- Commit often, push daily.
