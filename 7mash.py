from threading import Thread

numbers = [1,2,3,4,5,6,7,8,9,10]
def kop2(n):
    print(n*2)

new = []
for a in numbers:
    th = Thread(target=kop2,args=(a,))
    th.start()
    new.append(th)

for a in new:
    a.join()
