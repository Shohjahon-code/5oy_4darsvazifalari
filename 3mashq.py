from concurrent.futures import ThreadPoolExecutor

scores = [66, 90, 68, 59, 76, 60, 88, 74, 81, 65]

new = []
def son(a):
    if a > 75:
        new.append(a)

with ThreadPoolExecutor() as executor:
    executor.map(son, scores) 

print(new)
