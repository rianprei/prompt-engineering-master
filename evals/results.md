# Resultados de avaliação

## 14/12/2026 — piloto de texto e código, Codex 0.177.4

A = brief manual. B = o mesmo pedido reescrito por `gpt-6-luna` com o gerador da skill e trecho de roteamento, em uma chamada para os seis casos. Os dois executaram em `gpt-6-luna` (`low`), com login ChatGPT, em sessões novas, sem ferramentas e com ordem alternada por caso. Gabaritos preparados antes, não incluídos nos prompts. JSON avaliado por tipos e valores exatos; código executado offline em cinco testes. [Dados, prompts, respostas e telemetria](pilot-luna.json).

| Caso de teste | A primeira | B primeira | A depois do teto | B depois do teto |
|---|---|---|---|---|
| Fila: revisão, prioridade e horário | Falhou | Falhou | Falhou | Falhou |
| Política com fonte e campo ausente | Passou | Passou | Passou | Passou |
| Estoque: transferências e reservas | Falhou | Falhou | Falhou | Falhou |
| Extração em espanhol | Passou | Passou | Passou | Passou |
| Python: união de intervalos | Passou | Passou | Passou | Passou |
| Handoff com aprovação pendente | Passou | Passou | Passou | Passou |

Resultado: **4/6 para cada variante**, tanto na primeira resposta como após o teto de um re-prompt por falha. Cada variante recebeu dois re-prompts, em sessões novas com a tentativa anterior reapresentada e o mesmo feedback genérico; nenhum recuperou o caso. Em B, a reescrita da fila passou a sugerir objetos quando o gabarito esperava IDs; além dessa ambiguidade, as duas variantes erraram a ordem. No estoque, as duas erraram o total de 28 unidades.

| Medida da CLI | A | B |
|---|---:|---:|
| Mediana da primeira chamada (s) | 4,717 | 4,386 |
| Total de entrada nas 8 chamadas, incluindo cache e contexto fixo | 166497 | 166735 |
| Tokens de entrada em cache | 87424 | 70784 |
| Total de saída nas 8 chamadas | 372 | 558 |

Para gerar B, conte mais 22684 tokens de entrada, dos quais 7808 servidos do cache, e 1050 de saída em uma chamada. Esses números são telemetria da CLI, não preço. Foram 17 chamadas na assinatura, sem chave metered: 12 tentativas iniciais, 4 re-prompts e 1 preparação de B. Um aviso de orçamento de skills da CLI não interrompeu as respostas e afeta a interpretação do contexto carregado.

Decisão: não alegar redução de retrabalho; preservar tipos de campos na reescrita e usar checagem ou ferramenta determinística em tarefas com ordenação, aritmética ou esquema estrito. O ajuste de preservação foi feito depois do piloto, não medido pelo piloto. Se for testar esse ajuste, use novos casos, sem treinar nos mesmos erros.

Limites: seis casos sintéticos com respostas reais, um modelo/configuração, sem julgamento humano de escrita aberta, sem comparação imagens/áudio/vídeo e sem teste específico sobre CoT. Não estima qualidade média nem latência típica.

## 14/12/2026 — ablação da regra de preservar o esquema

Ambas as variantes foram geradas pelo `gpt-6-luna` (`low`, Codex 0.177.4, login ChatGPT) em sessões separadas. A usa o trecho do gerador da skill sem a frase de preservação. B difere apenas por instruir a preservar os fatos, o esquema e os tipos dos itens. Os oito casos novos tinham gabarito congelado antes da geração e não foram usados para ajustar a regra. Cada prompt foi executado no mesmo modelo em sessão limpa, sem ferramentas, com ordem alternada e sem re-prompt. [Prompts, saídas e telemetria](schema-pilot-luna.json).

| Medida | A | B |
|---|---:|---:|
| Forma da resposta correta (chaves, tipos, tamanho de listas) | 8/8 | 8/8 |
| JSON exato pelo gabarito, com ordem de listas preservada | 7/8 | 7/8 |
| Mediana da chamada-alvo (s) | 3,860 | 3,658 |
| Tokens de entrada no alvo, incluindo cache e contexto fixo | 148024 | 148054 |
| Tokens de saída no alvo | 217 | 217 |
| Tokens de entrada/saída para gerar os oito prompts | 19941/869 | 19955/901 |

O único desacordo foi `mapa-de-quadros`: o gabarito esperava só o nome de cada aviso; o pedido dizia “lista de avisos ativos como strings”. Os dois devolveram o aviso completo. O placar exato fica 7/8; a divergência revela ambiguidade do enunciado, não erro de tipo. Não houve perda de formato em nenhuma variante.

Diagnóstico posterior (fora do A/B): acrescentei aos dois prompts a mesma frase delimitando o nome do aviso. Ambos passaram no gabarito em sessões novas. A orientação fica em [Format Patterns](../references/patterns.md#format-patterns): especifique o significado do valor quando nome, código e descrição são diferentes.

Foram 20 chamadas da assinatura: duas para reescrever os pedidos, 16 alvos e duas diagnósticas. O primeiro launcher abortou por classificar dois avisos de inicialização como erro. A geração de A já tinha terminado (exit 0, `turn.completed`, sem ferramenta) e foi recuperada do log sem nova chamada. Não houve falha de transporte pontuada como erro de resposta. Para recontar sem rede, execute `python3 evals/check_schema_pilot.py` no clone.

Limites: uma geração em lote por variante, um modelo/configuração e oito tarefas sintéticas de JSON. Não houve ganho medido com a frase adicional nesse recorte. O diagnóstico orienta a especificação do campo; não prova benefício geral nem entra no placar.

## 15/12/2026 — teste isolado de “Take a deep breath”

Em oito casos novos, B acrescentou apenas `Take a deep breath.` ao pedido de A. Não houve instrução adicional para raciocinar em etapas. Mesmo `gpt-6-luna` (`low`, Codex 0.177.4, login ChatGPT), sessões limpas, ordem alternada, sem ferramentas e sem re-prompts. Gabaritos congelados antes da primeira chamada; correção exata de valores e tipos JSON. [Dezesseis respostas reais e telemetria](breath-pilot-luna.json).

| Recorte | A | B |
|---|---:|---:|
| Cálculo e raciocínio numérico | 0/4 | 0/4 |
| Extração | 3/4 | 3/4 |
| Total | 3/8 | 3/8 |

Ambas as variantes erraram os mesmos cinco casos: quatro numéricos e um de ordenação. As 16 chamadas completaram sem ferramenta nem falha de transporte. O teste não mostrou ganho com a frase isolada. A amostra pequena, o piso no recorte numérico e o uso de um único modelo em esforço `low` impedem concluir que a frase nunca ajuda. Não é uma replicação da instrução completa do OPRO. Recontagem: `python3 evals/check_schema_pilot.py evals/breath-pilot-luna.json`.

## 15/12/2026 — extração por linha de imagem anexada

Quatro cartões PNG sintéticos, gerados localmente e congelados por hash antes das chamadas: [baias](vision-inputs/dock-scan.png), [estações](vision-inputs/lamp-readings.png), [gavetas](vision-inputs/sample-inventory.png), [caixas](vision-inputs/label-register.png). A recebeu a imagem e o pedido direto de extração; B recebeu a mesma imagem e a mesma pergunta com uma instrução extra para localizar a linha pelo rótulo e copiar só suas células. Mesmo `gpt-6-luna` (`low`, Codex 0.177.4, login ChatGPT), oito chamadas com anexos reais, sessões limpas, ordem alternada, sem ferramenta nem re-prompt. [Saídas, gabaritos e hashes](vision-pilot-luna.json).

**Resultado: 4/4 respostas JSON exatas em cada variante.** O pedido direto já acertou todos os cartões, portanto o recorte não mede ganho com a instrução de localização. O teste é de leitura de imagem, não de geração multimodal. Recontagem: `python3 evals/check_schema_pilot.py evals/vision-pilot-luna.json`.

## 15/12/2026 — glossário na transcrição local

Quatro falas inglesas sintéticas, geradas com eSpeak NG antes do teste: [catálogo](audio-inputs/catalog.flac), [caixa](audio-inputs/crate.flac), [teste](audio-inputs/trial.flac), [painel](audio-inputs/panel.flac). Mesmo `faster-whisper` 1.2.1, Whisper base CTranslate2 (`ebe41f70d5b6dfa9166e2c581c45c9c0cfc57b66`), CPU `int8`, beam 5 e temperatura 0; ordem alternada. B acrescentou somente um glossário via `initial_prompt`, igual para todos os clipes, com quatro termos-alvo e quatro distratores. O modelo foi baixado separadamente; as oito transcrições rodaram localmente, sem endpoint de inferência. [Respostas brutas, timecodes, hashes e configuração](audio-pilot-whisper.json).

| Medida | A: sem glossário | B: com glossário |
|---|---:|---:|
| Distância de edição / palavras de referência | 17/44 | 11/44 |
| WER sem pontuação ou distinção de caixa | 38,64% | 25,00% |
| WER equiparando números escritos e dígitos de 0 a 9 | 22,73% | 13,64% |
| Termos-alvo transcritos | 2/4 | 4/4 |
| Clipes com timecode posterior ao fim do arquivo | 0/4 | 2/4 |

O glossário ajudou os termos neste recorte; um clipe piorou em palavras totais. Dois fins de segmento em B vieram como 7,00 s em clipes de 5,14 s e 4,19 s. Valide timecodes pela duração do arquivo, separadamente da transcrição. Quatro locuções sintéticas de uma voz não permitem inferir ganho geral, nem há medida da precisão de timecodes que não ultrapassam a duração. Recontagem offline: `python3 evals/check_audio_pilot.py evals/audio-pilot-whisper.json`.

## 15/12/2026 — eventos em quadros extraídos de vídeo

Três MP4 sintéticos de quatro segundos: [eventos](video-inputs/event-panel.mp4), [leituras](video-inputs/scan-panel.mp4) e [prateleiras](video-inputs/rack-panel.mp4). O FFmpeg extraiu de cada MP4 quadros em 0,5 s, 1,5 s, 2,5 s e 3,5 s; compare as folhas de [eventos](video-inputs/event-panel.png), [leituras](video-inputs/scan-panel.png) e [prateleiras](video-inputs/rack-panel.png). Só as folhas em PNG chegaram ao modelo. Em seis chamadas do mesmo `gpt-6-luna` (`low`), B acrescentou apenas a instrução para seguir a ordem temporal e retornar o tempo impresso, não o índice do quadro. [Saídas, amostras e hashes](video-frames-pilot-luna.json).

**Resultado: 3/3 em cada variante.** A baseline já acertou todos os eventos e todos os tempos estavam escritos na própria imagem. Isso testa leitura de quadros ordenados, não leitura nativa de MP4, inferência de duração nem eventos entre amostras. Recontagem: `python3 evals/check_schema_pilot.py evals/video-frames-pilot-luna.json`.

## 15/12/2026 — diagnóstico de timecodes do Whisper local

Repeti os quatro clipes do piloto de áudio com o mesmo glossário nas duas variantes. Mantive modelo, revisão, configuração e ordem alternada. Só B ativou `word_timestamps=True`. A duração de cada FLAC veio de `ffprobe`; a auditoria confere o limite em tempos de segmentos e de palavras. [Saídas brutas, tempos e configuração](audio-word-times-whisper.json).

O texto não mudou em nenhum clipe: 11 edições em 44 palavras (25,00% WER) nas duas variantes. Timecode além da duração: 2/4 sem alinhamento por palavra e 0/4 com alinhamento. Os dois fins de 7,00 s passaram a 4,72 s em um clipe de 5,14 s e 3,76 s em um de 4,19 s. Isso corrige o sintoma nesta amostra reaproveitada, mas não comprova a precisão dos tempos nem generalização. Recontagem: `python3 evals/check_audio_pilot.py evals/audio-word-times-whisper.json`.
