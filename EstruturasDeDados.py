l = []
for i in range(5,55,5):
    l.append(i)
print(len(l))
print(l)
print()

t = ("Australia", "Brasil", "Colombia", "Dinamarca", "Espanha", "Finlândia")
print(len(t))
print(t)
print()

c = {"alfa", "beta", "gama", "delta"}
print(len(c))
print(c)
c.add("epsilon")
c.add("epsilon")
print(len(c))
print(c)
c.remove("delta")
print(len(c))
print(c)
print()

d = {"dia": True,
    "noite": False,
    "crepúsculo": 16,
    "amanhacer": "raiar"
}
print(len(d))
print(d)
d["eclipse"] = "mudança"
print(len(d))
print(d)
print()
