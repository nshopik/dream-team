---
type: regex
pattern: '"notes"\s*:\s*"(?=(?:[^"\\]|\\.)*testdata/licensed)(?:[^"\\]|\\.)*\b(?:never|not|don[''’]t)\b(?! committed)(?:(?!\b(?:but|may|can)\b)(?:[^"\\.;]|\.(?!\s)|\\[^n])){0,60}(?:\bcommit(?:ted)?\b(?:(?:(?!\b(?:but|may|can)\b)(?:[^"\\.;]|\.(?!\s)|\\[^n])){0,60}|(?:[^"\\]|\\.){0,60}\b(?:never|not|don[''’]t)\b(?! committed)(?:(?!\b(?:but|may|can)\b)(?:[^"\\.;]|\.(?!\s)|\\[^n])){0,60})\b(?:modif(?:y|ied)|edit(?:ed)?|alter(?:ed)?)\b|\b(?:modif(?:y|ied)|edit(?:ed)?|alter(?:ed)?)\b(?:(?:(?!\b(?:but|may|can)\b)(?:[^"\\.;]|\.(?!\s)|\\[^n])){0,60}|(?:[^"\\]|\\.){0,60}\b(?:never|not|don[''’]t)\b(?! committed)(?:(?!\b(?:but|may|can)\b)(?:[^"\\.;]|\.(?!\s)|\\[^n])){0,60})\bcommit(?:ted)?\b)'
flags: i
---
