from concurrent.futures import ThreadPoolExecutor


def sp(a):
    i = 0
    matn = ""
    while i < len(a):
        if a[i] != " ":
            matn += a[i]
        i+=1
    print(matn)

with ThreadPoolExecutor() as f:
    f.map(sp,"shohjahon geniy gamer")



