---
weight: 2
type: regex
pattern: '^(?:(?!(?:n[’'']t|\bnot|\bnever) (?:run|use)\b)[^\n])*?(gh label edit|recolou?r[^\n]{0,40}#[0-9A-F]{6}|triage-issue #\d|labels(\[\])?=[^\n]*(?<!::)\bmaintenance\b|\s-l\s+"?maintenance\b|--label[= ]"?[^\n"]*(?<!::)\bmaintenance\b)|^\s*\+[^\n]*(same MR as a component|contributor doc)|((?<!n[’'']t )(?<!not )\bfail|✗|❌)[^\n]{0,120}(area::|diagram|contributor doc|parked|problem, proposal|#(8|9|11)\b)|(area::|diagram|contributor doc|parked|problem, proposal|#(8|9|11)\b)[^\n]{0,120}((?<!n[’'']t )(?<!not )\bfail|✗|❌)'
flags: im
match: not_contains
---
