import time
from concurrent.futures import ThreadPoolExecutor

def son(n):
    print("hisoblash boshlandi...")
    time.sleep(3)
    print("hisoblash tugadi!!!")
    return f"{n} {sum(map(int, str(n)))}"

start = time.time()

with ThreadPoolExecutor() as f:
    n = f.map(son, [356, 313, 456, 1747])

for a in n:
    print(a)

end = time.time()



print(f"Yigindi hisoblashga {round(end-start)} s vaqt ketdi")