from concurrent.futures import ThreadPoolExecutor

words = ["Anna","Alexey","Alla", "Kazak", "Dom"]


new = []
def palid(a):
    if a.lower() == a.lower()[::-1]:
        new.append(a)

with ThreadPoolExecutor() as f:
    n = f.map(palid, words)

print(new)



