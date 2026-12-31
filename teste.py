from app import executar

def invalid(a):
    try:
        executar(a)
    except (ValueError, TypeError):
        return
    raise AssertionError('Esperava erro')
EX = {'nomes': ['Ana', 'Bia', 'Caio'], 'proibidos': [['Ana', 'Bia']], 'semente': 1}
r = executar(EX)
assert len(set(r.values())) == 3 and all((k != v for k, v in r.items())) and (r['Ana'] != 'Bia')
invalid({'nomes': ['A', 'A']})
invalid({'nomes': ['A', ' A ']})
invalid({'nomes': ['A', 'B'], 'proibidos': [['A', 'B']]})
print('Testes aprovados')
