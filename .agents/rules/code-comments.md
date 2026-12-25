# Code comment rules

Apply when writing, changing or reviewing code. By default, write no comments. A comment is only for a place where a developer who does not know about it would introduce a bug.

- Write one line: what not to do, and why.
  - Example: `// Not before the commit: a failed write would leave the cache ahead of the database.`
- Never write the following in a comment.
  - Content of the specification or the spec: behaviour, wording, what a value is for, versions
  - What the code does
  - The state of another file
  - What is not decided yet, or is to be done later
- If a comment would have to change whenever the behaviour changes, do not write it. Show it with names and structure instead.
- When you change code, remove the comments on that code that do not meet these rules. Never extend them.
