from concurrent.futures import ThreadPoolExecutor

matn = input("soz kiriting: ")

new = []
def soz(a):
    if a.lower() == "e":  
        new.append("3")
    else:
        new.append(a)

with ThreadPoolExecutor() as f:
    f.map(soz, matn) 

n = "".join(new)
print(n)
