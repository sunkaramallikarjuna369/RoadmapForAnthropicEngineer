# 📝 Quiz — Git and GitHub

## Question 1
What command stages files for commit?

<details><summary>Show Answer</summary>

**Answer:** `git add filename`

**Explanation:** `git add` moves files from your working directory to the staging area. Think of it as putting items in a box before sealing it (committing).
</details>

---

## Question 2
Why should you NEVER commit .env files?

<details><summary>Show Answer</summary>

**Answer:** They contain API keys and secrets that would be exposed to anyone who can see the repository.

**Explanation:** Once committed, secrets live in Git history forever (even if you delete the file later). Always add .env to .gitignore BEFORE your first commit.
</details>

---

## Question 3
What is the difference between `git add .` and `git add specific_file.py`?

<details><summary>Show Answer</summary>

**Answer:** `git add .` stages ALL changed files (risky — may include secrets). `git add specific_file.py` only stages that one file (safer).

**Explanation:** Always prefer adding specific files. Using `git add .` can accidentally stage .env files, temporary files, or other things you do not want committed.
</details>

---

## Question 4
What does `git clone` do?

<details><summary>Show Answer</summary>

**Answer:** Creates a local copy of a remote repository.

**Explanation:** `git clone https://github.com/user/repo.git` downloads the entire repository with all its history to your computer, creating a new directory.
</details>

---

## Question 5
What is a Git branch used for?

<details><summary>Show Answer</summary>

**Answer:** A branch lets you work on changes without affecting the main code.

**Explanation:** Think of it as a parallel notebook. You can experiment on a branch, and if it works, merge it back into main. If it fails, delete the branch without affecting anything.
</details>
