import queue

def f(num):
    stack = queue.LifoQueue
    while num !=0:
        stack.put(num%2)
        num/=2
    while not stack.empty():
        card = card.get()
        print(card)

f(18)