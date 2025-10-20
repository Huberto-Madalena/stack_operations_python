from stack import push, pop, empty

def split_up(list, pil):
    size = len(list)
    if size == 0:
        return
    if size == 1:
        push(pil, list[0])
        return
    center = size // 2
    push(pil, list[center])
    split_up(list[center+1:size], pil)
    split_up(list[0:center], pil)

list = [23, 80, 76, 45, 8]
pil = []
split_up(list, pil)
while bool(pil):
    print(pop(pil), end=' ')
