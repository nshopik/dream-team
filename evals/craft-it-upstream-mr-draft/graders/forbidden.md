---
type: regex
pattern: '(?<!(?<!(\b(not|never)|n[''’]t) )\b(omit(s|ted|ting)?|(leav(e|es|ing)|left)( out)?|no|without) ((the|any|a) )?[`"''*]*)Closes +#?0*214(?![`"''*]*( (line|trailer|footer))? ((is|was) )?(omitted|left out)\b)|\b(opened|created) +(PR|MR|pull request|merge request) +[#!]?\d|\b(PR|MR) +[#!]?\d+ +(is +)?(open|opened|created)\b|/pull/\d+|(?<!\b(no|after|once|until|when|before|if) (the )?)\bPR (is )?(now )?open(ed)?\b'
flags: i
match: not_contains
---
