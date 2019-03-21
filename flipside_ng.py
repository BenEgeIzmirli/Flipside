from Flipside import Traversable
from bitarray import bitarray

def main():
    t = Traversable()
    t["a"] = 420
    t["b/a"] = 69
    t["b/b/a"] = 666
    t["b/b/b"]
    for i in range(5):
        t["c:"] = i
    t["d"]
    print(t.display(True))

if __name__ == "__main__":
    main()
