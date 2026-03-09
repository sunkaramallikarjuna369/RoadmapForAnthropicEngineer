# 📝 Quiz — JSON and Data Formats

## Question 1
What Python function converts a JSON string into a Python dictionary?

<details>
<summary>Show Answer</summary>

**Answer:** `json.loads()`

**Explanation:** `json.loads()` (load string) parses a JSON string into a Python object. `json.load()` (no 's') reads from a file. `json.dumps()` does the reverse — converts Python to JSON string.
</details>

---

## Question 2
What is wrong with this JSON? `{'name': 'Claude', 'version': 3}`

<details>
<summary>Show Answer</summary>

**Answer:** JSON requires double quotes, not single quotes.

**Explanation:** Valid JSON: `{"name": "Claude", "version": 3}`. Python dictionaries accept single or double quotes, but JSON strictly requires double quotes. This is the #1 JSON error beginners make.
</details>

---

## Question 3
How do you safely access a key that might not exist in a parsed JSON response?

<details>
<summary>Show Answer</summary>

**Answer:** Use `.get("key", default_value)`

**Explanation:** `data.get("key", "default")` returns the default if the key is missing, instead of raising a `KeyError`. This is essential when parsing API responses that may have optional fields.
</details>

---

## Question 4
What is the difference between `json.dump()` and `json.dumps()`?

<details>
<summary>Show Answer</summary>

**Answer:** `json.dump()` writes to a file, `json.dumps()` returns a string.

**Explanation:** The 's' stands for 'string'. `json.dump(data, file)` writes directly to a file object. `json.dumps(data)` returns the JSON as a Python string. Similarly, `json.load(file)` reads from a file, and `json.loads(string)` parses a string.
</details>

---

## Question 5
In a Claude API response, how do you extract the text from the content array?

```python
response = {"content": [{"type": "text", "text": "Hello!"}]}
```

<details>
<summary>Show Answer</summary>

**Answer:** `response["content"][0]["text"]`

**Explanation:** The `content` field is an array (list) of blocks. Each block has a `type` and content field. For text blocks, access `["text"]`. In production, always check that content is not empty first: `response.get("content", [{}])[0].get("text", "")`.
</details>
