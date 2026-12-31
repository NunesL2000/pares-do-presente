# Pares do Presente

Versão inicial em desenvolvimento.

Sorteio com restrições. Aplicação local de linha de comando.

## Requisitos e uso

A verificação usou Python 3.13.3 no Windows. Python 3.10 é referência e ficou fora do ensaio. Na pasta deste projeto, execute no PowerShell:

```powershell
python app.py '{"nomes":["Ana","Bia","Caio"],"proibidos":[["Ana","Bia"]],"semente":1}'
```

O argumento é uma solicitação JSON completa; a resposta JSON aparece na saída padrão. Erros retornam código 1.

## Testes

```powershell
python teste.py
```

## Limites

Máximo 12 participantes; restrições direcionais; sorteio não uniforme nem criptográfico.

## Evidência de teste

A suíte e o roteiro com Python 3.13.3 no Windows verificaram uma atribuição por pessoa, ausência de autoatribuição, assimetria de restrições, caso impossível e limites de 12 e 13 participantes.

## Pendências e privacidade

A checagem de nomes repetidos ignora espaços externos e preserva a caixa. Informe os nomes exatamente como cadastrados nas restrições. A saída completa inclui todos os pares. Guarde a saída em local privado e use nomes fictícios em relatos. A semente reproduziu a saída para a mesma entrada e ambiente testado. Outras versões e distribuição uniforme ficam fora do escopo.

## Contribuição e licença

Inclua uma lista fictícia mínima e as restrições direcionais esperadas. Consulte a [licença MIT](LICENSE).
