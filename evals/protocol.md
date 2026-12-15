# Protocolo de avaliação A/B

Compare prompt gerado e prompt manual no mesmo alvo. Use checagem objetiva para formato, fatos conhecidos ou código; use julgamento humano para qualidade aberta. O linter não substitui nenhum dos dois.

## Métrica principal

**Taxa de acerto na primeira tentativa e re-prompts até aceitar.** Um resultado que não passou até o teto é falha, não um caso a excluir. Re-prompts não substituem validação de conteúdo.

## Protocolo A/B (1 tarefa, ~5 min)

1. Fixe dados, gabarito/critérios, teto de re-prompts e custo antes de executar. Em extração, defina o significado do valor (ID, nome ou descrição), não só tipo, chave e ordem. Separe casos de ajuste dos casos retidos para teste.
2. Escreva A; gere B para o mesmo pedido sem mostrar A nem o gabarito. Preserve regras e tipos de saída. Se estiver testando apenas uma técnica, varie só esse eixo.
3. Rode A e B em sessões limpas separadas, com o mesmo modelo, versão, esforço e ferramentas. Alterne a ordem. Para julgamento humano, esconda o rótulo quando possível.
4. Registre acerto inicial, re-prompts, falha após o teto, tempo e tokens/custo quando fornecidos. Use o mesmo feedback nas duas variantes; se uma tentativa for replay em sessão nova, registre isso.
5. Registre também empates, falhas de transporte, casos ambíguos e vitórias de A. Um aviso da CLI não torna uma resposta completa inválida. Se ajustar o enunciado depois de ver um erro, registre a nova tentativa como diagnóstico, sem recontar o piloto.

## Log de resultados

Registre em [results.md](results.md). Inclua arquivos brutos se os dados puderem ser publicados:

```
| data | modelo/config | tarefa | acerto inicial A/B | re-prompts e resultado A/B | tempo/tokens | limites |
```


## O que o log responde com o tempo

- Skill ganha em qual categoria de ferramenta e perde em qual
- Quais seções de tool-routing.md estão desatualizadas (B perde consistente numa ferramenta → revisar seção)
- Se o fast path gera prompt pior que o caminho completo

## O que isso NÃO é

Não é benchmark científico: N pequeno, avaliador é você, sem cegamento. É trilha de evidência pessoal — suficiente pra decidir se a skill paga o próprio custo no SEU uso.

## Testes automatizados (o que existe)

`evals/golden_cases.json` tem 31 prompts fixos, cada um com o resultado esperado do validador (`scripts/validate_prompt.py`). Eles testam o validador: se uma regra mudar sem querer, um caso quebra. Não medem se a ferramenta-alvo responde bem; isso continua sendo o A/B manual acima. Rode com `python3 -m unittest discover -s tests -v`. Também existem `tests/test_image_catalog.py` (confere a consistência interna do catálogo de modelos de imagem: IDs, preços, proporções e tamanhos, e entre o JSON e o Markdown) e `tests/test_check_repo.py` (testa os contratos de `scripts/check_repo.py`). Nenhum desses testes chama a API: eles conferem consistência interna, não se o modelo ainda aceita o valor.

Os resultados gravados dos pilotos de JSON e áudio podem ser recontados offline pelos comandos em [results.md](results.md). A recontagem não gera respostas novas e não substitui um novo A/B.

## Avaliação de imagens (casos fixos)

`evals/image_cases.json` tem 8 pedidos fixos para o Nano Banana: 6 de geração e 2 de edição. Cada caso lista os critérios que uma pessoa avalia: fidelidade, composição, texto, identidade, preservação e restrições. Um caso é um pedido, não um resultado. Cada execução paga precisa da sua própria aprovação, e nada nesse arquivo chama a API.

- Rodar: `python3 -m studio plan --case ID`. Caso de edição: `plan --case ID --from RUN_ID`. Depois, o fluxo de aprovação de [`studio/README.md`](../studio/README.md).
- Avaliar: `rate RUN --rating N --criterion NOME=N`, com nota de 1 a 5 por critério. Vale a nota mais recente.
- Comparar: `compare ID` agrupa as execuções por variante (modelo, proporção, tamanho, nível de pensamento, geração ou edição) e mostra contagens e médias. Não aponta vencedor.
- O que as checagens automáticas medem: formato, largura, altura, bytes, proporção dentro de 2 % (tolerância local). Não medem fidelidade, legibilidade do texto nem identidade. Essas são julgamentos de uma pessoa.
- Não tire conclusão de superioridade com `n` pequeno. Uma diferença de médias com uma ou duas execuções por variante não é evidência.
- Execuções com o provedor fake são excluídas da comparação.

O piloto de texto em [results.md](results.md) não gerou imagens. Os testes offline cobrem o transporte com simulação; eles não confirmam contratos, preços ou qualidade atuais dos provedores.

## Toda claim carrega sua limitação junto, não separada

Se um resultado do log virar afirmação em README/SKILL.md ("a skill reduz re-prompts em X%"),
a limitação anda junto na mesma frase, não num rodapé genérico. Formato: **claim + condição em
que ela vale + o que ela não prova**. Ex: "3 de 3 testes com Midjourney tiveram 0 re-prompts
via skill vs. 1-2 manual — N=3, mesmo avaliador sem cegamento, não prova generalização pra
outras ferramentas." Uma claim sem essas duas cláusulas anexadas não entra em doc público —
fica só no log.
