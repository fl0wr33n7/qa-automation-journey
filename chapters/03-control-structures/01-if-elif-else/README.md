# Lecția 1: if / elif / else

Programul ia decizii: verifică o condiție și execută un bloc de cod
doar dacă condiția e adevărată.

```python
age = 20
if age >= 18:
    print("adult")
elif age >= 13:
    print("teenager")
else:
    print("child")
```

Reguli:
- Condiția se termină cu `:`
- Codul din bloc e indentat cu 4 spații
- `elif` = "altfel, dacă" — se verifică doar dacă primul `if` e fals
- `else` prinde tot ce rămâne
- Se execută UN SINGUR bloc: primul a cărui condiție e adevărată

Greșeala clasică: `=` (atribuire) în loc de `==` (comparație).

## Cum lucrezi

1. Citește teoria de mai sus.
2. Deschide `exercises.py` și completează cele trei funcții.
3. Rulează `pytest` în acest folder.
4. Când toate testele trec, lecția e gata — fă commit și push.
