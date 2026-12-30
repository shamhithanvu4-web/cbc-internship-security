\# Build it yourself: Count per country



The security team asks you for one function. Nobody gives you the code: you write it, and GitHub checks it for you.



\## The task



For every country, count the sign-in attempts whose fails is at least t. Return a list of \[country, count] pairs, only for a country that has at least one. Biggest count first; when two counts are equal, the country that comes first from A to Z goes first.



\## Your function



Write `count\_at\_least(rows, t)` in `solo/solve.py`. Each row is a dict with `id`, `cat` (the country) and `num` (the fails). `load\_rows()` in `solo/rows.py` reads your own data file `solo/data.csv` (47 sign-in attempts).



\## Rules



\- An empty list gives `\[]`.

\- t that is not a whole number, or smaller than 0: raise ValueError.

\- Never change the list you get (sort a copy).

\- Only the standard library. No AI-written code: you explain your code to your trainer / mentor in a review call.



\## A small example (the first 8 rows, t = 13)



| id | country | fails |

|---|---|---|

| 103 | us | 18 |

| 106 | in | 11 |

| 109 | us | 19 |

| 111 | br | 15 |

| 114 | br | 8 |

| 117 | de | 7 |

| 120 | sg | 6 |

| 121 | br | 6 |



Answer: `\[\["us",2],\["br",1]]`



\## The 6 checks



1-3. Your answer for 3 cases made for you (t = 13, 12, 22 on the first half)

4\. An empty list gives \[]

5\. A bad t is refused

6\. The rows you got are unchanged



Push to main: the Actions tab runs `solo` and shows Check 1 to Check 6. When all 6 are green, press \*\*Check my 6 checks\*\* in your classroom.



Do not change `solo/test\_solo.py`, `solo/rows.py`, `solo/data.csv` or `.github/workflows/solo.yml`: the Check button compares them.



