import random

def executar(a):
    if not isinstance(a, dict):
        raise ValueError('Informe um objeto JSON')
    nomes = a.get('nomes')
    proibidos = a.get('proibidos', [])
    if not isinstance(nomes, list) or len(nomes) < 2 or any(not isinstance(x, str) or not x.strip() for x in nomes):
        raise ValueError('Nomes inválidos ou repetidos')
    if len(nomes) > 12:
        raise ValueError('Máximo de 12 participantes')
    if len({nome.strip() for nome in nomes}) != len(nomes):
        raise ValueError('Nomes inválidos ou repetidos')
    if not isinstance(proibidos, list) or any((not isinstance(p, list) or len(p) != 2 or any((x not in nomes for x in p)) for p in proibidos)):
        raise ValueError('Restrições inválidas')
    rng = random.Random(a.get('semente'))
    ordem = nomes[:]
    rng.shuffle(ordem)
    resultado = {}
    inviaveis = set()

    def buscar(i, restantes):
        if i == len(ordem):
            return True
        estado = frozenset(restantes)
        if estado in inviaveis:
            return False
        candidatos = restantes[:]
        rng.shuffle(candidatos)
        for x in candidatos:
            if x != ordem[i] and [ordem[i], x] not in proibidos:
                resultado[ordem[i]] = x
                if buscar(i + 1, [v for v in restantes if v != x]):
                    return True
                del resultado[ordem[i]]
        inviaveis.add(estado)
        return False
    if not buscar(0, nomes):
        raise ValueError('Restrições impossíveis')
    return resultado
if __name__ == '__main__':
    import json, sys
    try:
        if len(sys.argv) != 2:
            raise ValueError('Informe JSON')
        print(json.dumps(executar(json.loads(sys.argv[1])), ensure_ascii=False, allow_nan=False))
    except (ValueError, TypeError, KeyError) as e:
        print(str(e), file=sys.stderr)
        sys.exit(1)
