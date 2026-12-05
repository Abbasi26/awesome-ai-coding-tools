# 🙌 Contributing to Awesome AI Coding Tools

Thanks for your interest in contributing!  
This list highlights the **best AI tools for developers** – from code generation to testing, debugging, and deployment.

Please follow the guide below to help us keep the list clean, useful, and easy to browse.

---

## 🧠 What to Add

We welcome tools that:

- Are **AI-powered** or **AI-enhanced**
- Are specifically **useful to developers**
- Are **publicly accessible** and have at least a **free tier**
- Are well-documented and have a clear use case

---

## ✅ Contribution Rules

- Add your tool to the **end of the relevant section**
- Use this format:

  ```markdown
  - **[Tool Name](https://example.com)** – One-line description of what it does.
  ```

## Offline duplicate check

The pull-request check compares the README against the contribution's base. It
flags increases in repeated primary HTTP(S) links in list bullets and accepts
unchanged legacy duplicates. It does not fetch URLs or guarantee reachability,
and ignores secondary links, reference links and fenced examples. To run it
locally after fetching your base branch:

```sh
baseline="$(mktemp)"
trap 'rm -f "$baseline"' EXIT
git show origin/main:README.md > "$baseline"
python3 scripts/list_lint.py "$baseline" README.md
```
