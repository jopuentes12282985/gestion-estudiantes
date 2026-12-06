from main import *

r=Registro(); r.agregar('002','B'); r.agregar('001','A')
assert r.listar()==[('001','A'),('002','B')]
try: r.agregar('001','C')
except ValueError: pass
else: raise AssertionError('Duplicado')

print("PASS: gestion-estudiantes")
