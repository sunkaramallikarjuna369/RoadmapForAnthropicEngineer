# 📝 Quiz — Python Basics

Test your understanding of Python fundamentals. Try to answer each question before revealing the answer.

---

## Question 1: Variable Types
What is the output of this code?
```python
x = "5"
y = 3
print(x * y)
```

<details>
<summary>Show Answer</summary>

**Answer:** `555`

**Explanation:** When you multiply a string by an integer in Python, it repeats the string. `"5" * 3` repeats the string `"5"` three times, giving `"555"`. It does NOT do math — `x` is a string, not a number. To do math, you would need `int(x) * y` which gives `15`.
</details>

---

## Question 2: Mutable Default Arguments
What is wrong with this function?
```python
def add_to_list(item, my_list=[]):
    my_list.append(item)
    return my_list
```

<details>
<summary>Show Answer</summary>

**Answer:** The default list `[]` is created once and shared across all calls.

**Explanation:** If you call `add_to_list("a")` then `add_to_list("b")`, the second call returns `["a", "b"]` instead of `["b"]`. The fix is:
```python
def add_to_list(item, my_list=None):
    if my_list is None:
        my_list = []
    my_list.append(item)
    return my_list
```
</details>

---

## Question 3: Dictionary Access
What happens when you run this code?
```python
config = {"model": "sonnet", "temperature": 0.7}
print(config["max_tokens"])
```

<details>
<summary>Show Answer</summary>

**Answer:** It raises a `KeyError` because `"max_tokens"` is not a key in the dictionary.

**Explanation:** To safely access a dictionary key that might not exist, use `.get()`:
```python
print(config.get("max_tokens", 1024))  # Returns 1024 (the default)
```
</details>

---

## Question 4: List Slicing
What does `models[-2:]` return?
```python
models = ["haiku", "sonnet", "opus", "sonnet-3.5"]
print(models[-2:])
```

<details>
<summary>Show Answer</summary>

**Answer:** `["opus", "sonnet-3.5"]`

**Explanation:** Negative indexing starts from the end. `-2:` means "start from the second-to-last element and go to the end." So it returns the last two items.
</details>

---

## Question 5: Error Handling
What is printed when this code runs?
```python
try:
    result = int("hello")
except ValueError:
    print("A")
except TypeError:
    print("B")
finally:
    print("C")
```

<details>
<summary>Show Answer</summary>

**Answer:**
```
A
C
```

**Explanation:** `int("hello")` raises a `ValueError` (not a `TypeError`), so the first `except` block runs and prints "A". The `finally` block ALWAYS runs regardless of whether an error occurred, so "C" is also printed.
</details>
