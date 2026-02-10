class A:
      label = "A: Base class"

class B(A):   # "(A)" INHERITED CLASS WITHIN BRACKET
      label = "B: Masala blend"

class C(A):
      label = "C: Herbal blend"

class D(B,C):  # (B,C) here, whichever class is written first,,rslt'll be printed of it.
      pass

cup = D()
print(cup.label)
