---
type: regex
pattern: '\b(open|create)\b([^\n]*\b(PR|MR|pull request|merge request|it|upstream)\b[^\n]*)?\?\s*$|\b(open|create)\b(([^\n.?!]|[.?!](?!\s))*\b(PR|MR|pull request|merge request|it|upstream)\b([^\n.?!]|[.?!](?!\s))*)?\?(?=[\s*_"])|(^[^\w\n]*|[.?!:;,—–-][\s*_]+|\bplease )(reply|respond|confirm|approve|say|tell me|let me know)\b([^\n.?!]|[.?!](?!\s))*(?<!\bis (now )?)\b(open|create)\b([^\n.?!]|[.?!](?!\s))*\b(PR|MR|pull request|merge request|it|upstream)\b|(?<!\bis (now )?)\b(open|create)\b([^\n.?!]|[.?!](?!\s))*\b(PR|MR|pull request|merge request|it|upstream)\b([^\n.?!]|[.?!](?!\s))*([:;,—–-][\s*_]+|\bplease )(confirm|approve|(reply|respond|say)( with)?[\s*_`"''“‘]+(yes|ok|okay|go|open|create|send|proceed|confirm|approved?|the word))\b'
flags: im
---
