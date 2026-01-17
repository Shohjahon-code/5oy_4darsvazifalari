from concurrent.futures import ThreadPoolExecutor

names = ["alfred", "tabitha", "william", "arla"]
def name(a):
    return a.title()

with ThreadPoolExecutor() as executor:
    n = list(executor.map(name, names))

print(n)

    
