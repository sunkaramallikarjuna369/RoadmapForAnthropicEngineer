# 📝 Quiz — Command Line Basics

## Question 1
What command creates a new virtual environment?

<details><summary>Show Answer</summary>

**Answer:** `python -m venv .venv`

**Explanation:** This creates an isolated Python environment in a `.venv` folder. Always use virtual environments to avoid package conflicts between projects.
</details>

---

## Question 2
How do you activate a virtual environment on Mac/Linux?

<details><summary>Show Answer</summary>

**Answer:** `source .venv/bin/activate`

**Explanation:** After activation, you will see `(.venv)` in your terminal prompt. On Windows, use `.venv\Scripts\activate` instead.
</details>

---

## Question 3
What does `pip freeze > requirements.txt` do?

<details><summary>Show Answer</summary>

**Answer:** Saves a list of all installed packages and their versions to a file.

**Explanation:** This creates a snapshot of your dependencies so others can install the exact same versions with `pip install -r requirements.txt`.
</details>

---

## Question 4
What command shows your current directory?

<details><summary>Show Answer</summary>

**Answer:** `pwd` (print working directory)

**Explanation:** Always know where you are before running commands. If you get "file not found" errors, check your current directory with `pwd` first.
</details>

---

## Question 5
Why should you NOT install packages globally with pip?

<details><summary>Show Answer</summary>

**Answer:** Global installs cause version conflicts between different projects.

**Explanation:** Project A might need anthropic v0.18 while Project B needs v0.20. Virtual environments give each project its own isolated set of packages.
</details>
