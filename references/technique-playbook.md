# Engenharia de prompt: passo a passo

Guia em português para cada entrada do [catálogo de técnicas](technique-catalog.md). Busque pelo nome canônico no arquivo ou use o índice. Em cada entrada: prepare o insumo, aplique o método e verifique a saída.

- **PROMPT:** pode ser uma instrução no chat ou um pipeline com chamadas, entradas e ferramentas próprias. Confira o primeiro passo antes de copiar só a redação.
- **VENDOR:** depende da interface e da versão do provedor. Confira a compatibilidade antes de rodar. Entradas arquivadas explicam como substituir o recurso.
- **TRAINING-TIME:** depende de treinamento, checkpoint já treinado ou acesso ao modelo e à sua implementação; não é um prompt de chat.
- **VERIFIED** indica o status da fonte no catálogo, não que todos os passos foram executados neste projeto. **NOT VERIFIED** indica hipótese ou descrição secundária; use os passos só para avaliar, não como procedimento original comprovado.

Para recursos sensíveis, as entradas cobrem reconhecimento e defesa, não instruções de ataque. Comece com uma baseline direta e use a mesma tarefa e o mesmo critério ao comparar. Para exemplos completos de redação, consulte os [templates](templates.md); para sintaxe por alvo, use o [roteamento](tool-routing.md).

## Índice

- [2.1 Agentes, recuperação e ferramentas](#21-agentes-recuperação-e-ferramentas)
- [2.2 Otimização de prompts](#22-otimização-de-prompts)
- [2.3 Compressão de prompts](#23-compressão-de-prompts)
- [2.4 Ensembles e autoconsistência](#24-ensembles-e-autoconsistência)
- [2.5 Avaliação, extração e segurança](#25-avaliação-extração-e-segurança)
- [2.6 Exemplos no contexto](#26-exemplos-no-contexto)
- [2.7 Técnicas multilíngues](#27-técnicas-multilíngues)
- [2.8 Imagem, áudio, vídeo e 3D](#28-imagem-áudio-vídeo-e-3d)
- [2.9 Formato de saída e APIs](#29-formato-de-saída-e-apis)
- [2.10 Raciocínio e decomposição](#210-raciocínio-e-decomposição)
- [2.11 Verificação e correção](#211-verificação-e-correção)
- [2.12 Treinamento e contexto longo](#212-treinamento-e-contexto-longo)
- [2.13 Padrões de White et al.](#213-padrões-de-white-et-al)
- [2.14 Orientações de fornecedores](#214-orientações-de-fornecedores)
- [2.15 Viés, sensibilidade e ambiguidade](#215-viés-sensibilidade-e-ambiguidade)
- [3 Hipóteses e casos não verificados](#3-hipóteses-e-casos-não-verificados)

## 2.1 Agentes, recuperação e ferramentas

[Definições e fontes desta seção](technique-catalog.md#21-agents-retrieval-multi-agent-and-tool-use).

### Retrieval-Augmented Generation (RAG)

**PROMPT · VERIFIED**

1. Separe o acervo em trechos com ID, versão e permissões por documento.
2. Busque pelos termos da pergunta; envie só passagens autorizadas. Peça resposta com IDs ou “não encontrado” e trate os trechos como dados.
3. Confira se cada afirmação aponta para uma passagem que a sustenta; meça também se a busca encontrou a fonte certa.

### GraphRAG

**PROMPT · VERIFIED**

1. Extraia entidades e relações com referência ao trecho; agrupe o grafo por comunidades.
2. Gere resumos de cada comunidade e combine os achados das pertinentes à pergunta global.
3. Compare com RAG por trechos em perguntas como “quais temas atravessam todo o acervo?”; abra as páginas que embasam cada tema.

### Automatic Reasoning and Tool-use (ART)

**PROMPT · VERIFIED**

1. Liste ferramentas reais e monte exemplos de tarefa, escolha de ferramenta e uso do retorno.
2. Recupere demonstrações parecidas e permita só chamadas do catálogo, com argumentos validados.
3. Em um caso novo, confira se a chamada ocorreu, se seus argumentos serviam à tarefa e se o resultado sustenta a resposta.

### ReAct (Reasoning and Acting)

**PROMPT · VERIFIED**

1. Defina funções permitidas, orçamento de chamadas e critério de parada.
2. Para cada lacuna, peça uma ação verificável, execute-a e devolva a observação real; decida se ainda falta evidência.
3. Encerre ao atingir o critério ou o teto; nunca aceite uma observação que não esteja no log.

### Reflexion

**PROMPT · VERIFIED**

1. Defina uma tarefa repetível e um avaliador: por exemplo, testes para um relatório CSV.
2. Depois de uma falha, registre o feedback e uma regra específica; inclua essa reflexão no contexto da próxima tentativa.
3. Compare tentativas com e sem a reflexão sob o mesmo limite; elimine anotações que contradizem os testes.

### Program-Aided Language Models (PAL)

**PROMPT · VERIFIED**

1. Descreva entradas, unidades e função a calcular; exija um programa curto que só computa o resultado.
2. Revise antes de rodar em um interpretador isolado, sem rede e com limite de tempo. Use a saída real no lugar do cálculo narrado.
3. Confira um caso de referência e um limite, como lista vazia; reporte erro de execução sem inventar valor.

### Tool-Integrated Reasoning Agent (ToRA)

**PROMPT · VERIFIED**

1. Disponibilize calculadora ou interpretador limitado e dê uma tarefa com pontos claros de verificação.
2. Alterne subproblemas com chamadas pequenas; devolva ao modelo os números e erros reais antes do próximo passo.
3. Confira unidades e resultado com uma conta independente; pare ao esgotar o orçamento de chamadas.

### TaskWeaver

**PROMPT · VERIFIED**

1. Registre apenas plugins autorizados e forneça o esquema dos dados a analisar.
2. Peça um plano com os plugins necessários; revise e rode o código do TaskWeaver em sandbox sem segredos.
3. Compare o artefato com um caso conhecido, por exemplo total por categoria; registre quais plugins executaram de fato.

### ReWOO (Reasoning WithOut Observation)

**PROMPT · VERIFIED**

1. Dê a lista de ferramentas e peça um plano que nomeie resultados intermediários, como `E1` e `E2`.
2. Execute o plano respeitando dependências, com chamadas independentes em paralelo só quando seguro; envie o mapa de evidências ao sintetizador.
3. Se uma evidência falhar, invalide passos que a usam e replaneje; não deixe o sintetizador preencher `E1` por conta própria.

### Reasoning via Planning (RAP)

**PROMPT · VERIFIED**

1. Modele estados, ações legais e recompensa de um problema fechado, como um quebra-cabeça de rotas.
2. Use o modelo para propor ações e simular consequências; rode MCTS com limites de profundidade e visitas.
3. Reexecute a rota escolhida nas regras reais; compare taxa de solução e custo com busca mais simples.

### Language Agent Tree Search (LATS)

**PROMPT · VERIFIED**

1. Use um ambiente que permita observar transições e restaurar estados, como um problema local de código.
2. Expanda ramos por MCTS, observe cada tentativa, atribua valor e reutilize reflexões de falhas para novas expansões.
3. Aceite a ação final apenas com um teste externo, como a suíte da tarefa; compare ao agente de trajetória única com o mesmo orçamento.

### Self-Debugging

**PROMPT · VERIFIED**

1. Mostre um exemplo independente de depuração e forneça o programa e o teste que falha.
2. Rode os testes isoladamente; relacione o erro a uma linha ou invariante e altere só o comportamento errado.
3. Reexecute a reprodução e os testes vizinhos; preserve a falha se a hipótese não se confirmou.

### Hypothetical Document Embeddings (HyDE)

**PROMPT · VERIFIED**

1. Gere um pequeno texto hipotético que pareça responder à pergunta, sem publicá-lo como fonte.
2. Calcule o embedding do rascunho com o mesmo encoder do índice e recupere documentos vizinhos reais.
3. Compare a recuperação com o embedding da pergunta; responda só com trechos reais e IDs verificados.

### Interleaving Retrieval with Chain-of-Thought (IRCoT)

**PROMPT · VERIFIED**

1. Comece recuperando documentos para a pergunta inteira e extraia a primeira entidade ou fato confirmado.
2. Formule a busca seguinte a partir da lacuna que restou desse fato; repita até fechar os saltos necessários.
3. Valide cada relação com um trecho diferente quando possível; encerre com incerteza se um elo crítico continuar ausente.

### Self-RAG

**TRAINING-TIME · VERIFIED**

1. Escolha checkpoint Self-RAG com tokenizer e tokens de reflexão do mesmo release; disponibilize um corpus indexado.
2. Implemente a lógica de decodificação que identifica pedidos de busca e avalia relevância e suporte. Para treinar, use dados com sinais de reflexão como no artigo.
3. Meça recuperação desnecessária, fração de afirmações sustentadas e qualidade versus buscar sempre; um prompt de chat não instala os tokens.

### Multi-Agent Debate

**PROMPT · VERIFIED**

1. Defina pergunta, orçamento de rodadas e rubrica independente; use uma tarefa permitida com gabarito.
2. Obtenha propostas separadas; compartilhe divergências para uma rodada de crítica baseada em evidência, sem permitir ações externas por conta própria.
3. Decida pelos testes ou fontes, não pelo consenso; compare com amostragem independente sob custo equivalente.

### Communicative agents, role-playing (CAMEL)

**PROMPT · VERIFIED**

1. Escreva dois papéis complementares, como tradutor e revisor, e um objetivo compartilhado.
2. Use prompts de início distintos e alterne entregas entre as instâncias, sem permitir que um papel amplie o escopo.
3. Pare por aceitação ou limite de turnos; confirme que o artefato final responde ao pedido humano original.

### MetaGPT

**PROMPT · VERIFIED**

1. Transforme um procedimento real em papéis e entregas explícitas: requisitos, implementação e teste, por exemplo.
2. Faça cada papel consumir o artefato anterior com contrato e registrar o que verificou; não conceda permissões novas por texto.
3. Exija aceite por etapa e rode os testes finais; avalie se a divisão reduz erros de passagem ou só aumenta latência.

### Demonstrate-Search-Predict

**PROMPT · VERIFIED**

1. Inclua uma demonstração de pergunta composta que vira subperguntas e buscas.
2. Separe a pergunta real, execute a busca de cada subproblema e passe respostas com suas fontes para a síntese.
3. Verifique se a síntese usa os elos certos e não omite subpergunta; não confunda com o DSP de palavras-guia.

### Active Retrieval Augmentation (FLARE)

**PROMPT · VERIFIED**

1. Use um modelo com sinal de confiança por token para propor o próximo trecho de uma resposta longa.
2. Quando o rascunho contiver termos de baixa confiança, derive uma consulta, recupere fontes e regenere aquele trecho com evidência.
3. Calibre o limiar em textos retidos; conte buscas, checagem factual e latência, não só fluidez.

### Imitate, Retrieve, Paraphrase (IRP)

**PROMPT · VERIFIED**

1. Dê um exemplo de estrutura e planeje o texto em seções, sem copiar a redação.
2. Busque fatos para cada seção e produza uma paráfrase com ligação aos trechos.
3. Confira números e sentido com os documentos; deixe explícitas as seções sem evidência.

### Verify-and-Edit

**PROMPT · VERIFIED**

1. Gere várias soluções independentes e selecione as premissas factuais que precisam de evidência.
2. Busque fontes para essas premissas e corrija os candidatos antes de fazer a agregação.
3. Compare o voto antes e depois da edição; rejeite mudanças sem uma passagem que as sustente.

### Ghost in the Minecraft (GITM)

**PROMPT · VERIFIED**

1. Use um mundo Minecraft de teste e um vocabulário fixo de ações aceito pelo controlador.
2. Divida um objetivo do jogo em subobjetivos; consulte a base de receitas e use feedback da execução para escolher ações.
3. Confirme o sucesso pelo estado do mundo ou inventário, não pelo relato; guarde só experiências realmente executadas.

### MRKL System (Modular Reasoning, Knowledge and Language)

**PROMPT · VERIFIED**

1. Cadastre módulos com contratos diferentes, como `calculadora` para contas e `busca` para documentos.
2. Classifique a tarefa e roteie só o necessário; valide argumentos e passe o retorno normalizado ao compositor.
3. Inclua classes fora da lista e confirme que pedem esclarecimento; meça erro de roteamento separado do erro de cada módulo.

### Voyager

**PROMPT · VERIFIED**

1. Isole um mundo Minecraft e limite ações e projetos por episódio.
2. Proponha tarefas com dificuldade crescente; gere habilidades de jogo, teste no mundo e armazene apenas código que cumpriu a ação.
3. Teste reutilização de uma habilidade em mundo novo e rejeite rotinas fora da API do jogo.

### Chain-of-Note (CoN)

**PROMPT · VERIFIED**

1. Busque, por exemplo, cinco documentos com IDs e inclua alguns irrelevantes no piloto.
2. Para cada trecho, anote qual parte da pergunta cobre e se é evidência, contradição ou ruído. Gere resposta a partir das notas.
3. Verifique a nota contra seu original e responda “não encontrado” se nenhuma passagem sustenta a resposta.

### Query Rewriting (Ma et al. 2023)

**PROMPT · VERIFIED**

1. Identifique entidade, período e restrições da pergunta; escolha o índice que receberá a consulta.
2. Gere uma versão adequada ao mecanismo de busca sem trocar esses elementos; recupere e responda com documentos reais.
3. Compare `recall@k` e condições preservadas versus a pergunta bruta; se houver deriva, use a consulta original.

### Chain-of-Knowledge (CoK)

**PROMPT · VERIFIED**

1. Mapeie premissas da tarefa para fontes complementares e guarde a ligação premissa → passagem.
2. Resolva um elo por vez e revise o estado sempre que uma fonte posterior contradisser fato anterior.
3. Antes de responder, confira a cadeia com fontes válidas e marque os elos que permaneceram contestados.

### Corrective RAG (CRAG)

**PROMPT · VERIFIED**

1. Fixe um avaliador de relação consulta–trecho e calibre faixas de relevância com exemplos rotulados.
2. Para evidência boa, extraia passagens úteis; para fraca, busque de novo em fontes permitidas; para mista, combine e filtre.
3. Meça ganhos em perguntas de recuperação fraca e confira que os trechos descartados não continham a resposta.

### AutoGen

**PROMPT · VERIFIED**

1. Escolha uma versão do framework e defina papéis, mensagens, ferramentas e condição de término em código.
2. Rode primeiro um fluxo local de leitura e síntese, com intervenção humana para ações externas.
3. Confira o rastro de turnos e resultados reais; teste também limite de turnos e falha de ferramenta.

### MemGPT

**PROMPT · VERIFIED**

1. Defina a memória ativa e o armazenamento externo autorizado, com retenção e recuperação por ID.
2. Quando o contexto encher, grave fatos verificáveis no armazenamento e recarregue apenas os relevantes usando o mecanismo do runtime.
3. Cruze o contexto com uma pergunta tardia sobre um fato conhecido; confira origem, política de retenção e exclusão, não só lembrança aparente.


## 2.2 Otimização de prompts

[Definições e fontes desta seção](technique-catalog.md#22-automatic-prompt-optimization-and-control).

### Meta-Prompting (prompt generation)

**PROMPT · VERIFIED**

1. Escreva um briefing com tarefa, ferramenta, limites e exemplos de entrada, sem entregar o gabarito da avaliação.
2. Peça uma reescrita do prompt que preserve os fatos, os tipos e o critério de saída.
3. Compare prompt inicial e novo em casos reservados; inspecione omissões antes de pontuar.

### Automatic Prompt Engineer (APE)

**PROMPT · VERIFIED**

1. Reúna pares entrada–saída para indução e reserve outros para avaliação.
2. Peça a um gerador várias instruções candidatas; execute-as no modelo-alvo e reamostre perto das mais bem pontuadas.
3. Use o melhor prompt no holdout com a métrica original; reporte custo e não escolha usando o próprio holdout.

### Gradient-free Instructional Prompt Search (GrIPS)

**PROMPT · VERIFIED**

1. Congele uma instrução inicial e divida-a em segmentos editáveis.
2. Gere vizinhos por inserção, remoção, troca ou paráfrase; avalie no conjunto de desenvolvimento e retenha o melhor sob um teto.
3. Reavalie o vencedor em dados novos; cheque que a pontuação não subiu à custa de uma restrição perdida.

### AutoPrompt

**TRAINING-TIME · VERIFIED**

1. Use um modelo congelado acessível por gradientes, um template com posições de gatilho e dados rotulados.
2. Estime quais tokens substitutos aumentam o objetivo nas posições; teste candidatos discretos e atualize só os gatilhos.
3. Compare ao template sem gatilho em casos retidos. Um endpoint de chat sem gradientes não executa esse método.

### Prompt Tuning (soft prompting)

**TRAINING-TIME · VERIFIED**

1. Congele o backbone e inicialize vetores de prefixo independentes do vocabulário.
2. Faça backpropagation só nesses vetores para a tarefa e salve o artefato com a revisão do modelo.
3. Carregue os vetores em uma sessão nova e compare ao prompt textual e à base congelada; não tente colar os vetores em um chat.

### Directional Stimulus Prompting (DSP)

**PROMPT · VERIFIED**

1. Defina o atributo a controlar, como termos que o resumo deve cobrir.
2. Extraia pistas curtas verificáveis do material e forneça-as ao gerador como direção, junto da tarefa e da fonte.
3. Meça cobertura das pistas e fidelidade separadamente; elimine pistas que introduzem informação ausente.

### Optimization by PROmpting (OPRO)

**PROMPT · VERIFIED**

1. Prepare pares prompt–nota obtidos no mesmo alvo, uma métrica e um orçamento de avaliações.
2. Mostre ao otimizador o histórico de candidatos e notas; proponha novos, pontue externamente e volte com as pontuações.
3. Compare o campeão com a baseline no holdout e registre o número de chamadas até o ganho.

### DSPy

**PROMPT · VERIFIED**

1. Defina assinaturas de entradas e saídas dos módulos e uma métrica de ponta a ponta.
2. Rode o compilador/otimizador DSPy suportado na versão usada com exemplos de treino e limite de chamadas.
3. Congele o programa otimizado e avalie no conjunto retido; controle versão, modelo e custos.

### TextGrad

**PROMPT · VERIFIED**

1. Modele o pipeline de geração como componentes editáveis e fixe um objetivo de qualidade.
2. Passe feedback textual da falha final para os componentes que a influenciaram; revise apenas variáveis marcadas como editáveis.
3. Rode o pipeline de novo em casos reservados e isole qual revisão ajudou; feedback em texto não é gradiente numérico.

### EvoPrompt

**PROMPT · VERIFIED**

1. Inicie uma população de prompts diferentes e uma função de fitness externa.
2. Use um LLM para gerar mutações e recombinações conforme o operador evolutivo escolhido; reavalie a cada geração.
3. Meça progresso sob orçamento fixo e só promova após holdout; não confunda com treinar o modelo-alvo.

### Promptbreeder

**PROMPT · VERIFIED**

1. Inicie populações de prompts de tarefa e de prompts de mutação, com exemplos de treino.
2. Use mutadores para propor novas instruções e permita que os próprios mutadores sejam atualizados; retenha descendentes por fitness.
3. Congele os vencedores e compare a uma busca sem mutadores evolutivos, usando os mesmos casos e orçamento.

### Meta Prompting (structure-oriented)

**PROMPT · VERIFIED**

1. Escreva um esqueleto abstrato da operação, como insumo → transformação → teste, sem resolver o caso-alvo.
2. Dê ao modelo o esqueleto, os campos e um caso novo; mantenha a estrutura explícita e os valores variáveis separados.
3. Use um caso com outras entidades para confirmar que o modelo reaplica a estrutura em vez de copiar o conteúdo.

### Dialogue-comprised Policy-gradient-based Discrete Prompt Optimization (DP2O)

**TRAINING-TIME · VERIFIED**

1. Use o pipeline de pesquisa do método, com casos rotulados e um avaliador de recompensa verificável.
2. Modele as conversas de edição discreta como trajetórias e atualize a política com o gradiente descrito na implementação.
3. Compare a política treinada a edições sem RL no holdout; documente o custo de treino e o orçamento de chamadas.

### Prompt Optimization with Textual Gradients (ProTeGi)

**PROMPT · VERIFIED**

1. Rode o prompt atual em um lote rotulado e guarde os erros com saída esperada e obtida.
2. Peça críticas textuais desses erros e edite o prompt na direção que os corrige; use busca para comparar candidatos.
3. Confirme que a melhoria aparece em exemplos novos e que as regras corretas do candidato original não sumiram.

### RLPrompt

**TRAINING-TIME · VERIFIED**

1. Congele o LLM que terá a tarefa e inicialize o pequeno gerador treinável de tokens de prompt.
2. Use a recompensa de tarefa para atualizar o gerador via soft Q-learning, mantendo o alvo congelado.
3. Compare prompts aprendidos com baseline humana no holdout; armazene tokens exatos ainda que a sequência não soe natural.

### PromptAgent

**PROMPT · VERIFIED**

1. Monte um conjunto de validação, um prompt inicial e operadores de edição guiados por erros.
2. Trate versões como nós e use MCTS para escolher expansões de acordo com as avaliações acumuladas.
3. Reexecute o melhor nó em casos cegos e compare à edição gulosa com o mesmo número de avaliações.

### PRewrite (Prompt Rewriting with Reinforcement Learning)

**TRAINING-TIME · VERIFIED**

1. Prepare pares de pedido e gabarito e um modelo reescritor separado do executor.
2. Amostre reescritas e recompense o reescritor pela nota que o executor obtém, conforme o laço RL do método.
3. Teste a política congelada em pedidos novos e verifique preservação de requisitos, não só a nota final.

### PromptWizard

**PROMPT · VERIFIED**

1. Forneça descrição da tarefa, exemplos rotulados e métrica à ferramenta/implementação do PromptWizard.
2. Itere entre revisão da instrução e seleção ou geração de exemplos com feedback; não misture o conjunto de teste na otimização.
3. Fixe o prompt e seus exemplos e compare com variantes “só instrução” e “só exemplos”.

### StablePrompt

**TRAINING-TIME · VERIFIED**

1. Prepare uma política treinável, uma função de pontuação e um orçamento de experimentos de RL.
2. Aplique o procedimento PPO adaptado do método aos prompts treináveis e guarde checkpoints e curvas de recompensa.
3. Compare acerto e estabilidade entre sementes e contra um prompt fixo; isso não é um parâmetro de inferência de chat.

### GPS (Genetic Prompt Search)

**PROMPT · VERIFIED**

1. Crie instruções iniciais com o mesmo conjunto few-shot e uma pontuação automática.
2. Execute operadores genéticos de mutação e seleção sobre tokens do prompt, preservando o contrato da tarefa.
3. Reavalie candidatos sobreviventes em entradas retidas e conte avaliações por ponto de ganho.

### PE2 (Prompt Engineering a Prompt Engineer)

**PROMPT · VERIFIED**

1. Entregue ao revisor o prompt inicial, descrição do problema e falhas concretas observadas.
2. Use uma meta-instrução estruturada para propor edições motivadas e localizar quais blocos mudam.
3. Verifique no mesmo executor se a versão nova corrige as falhas sem violar o formato ou os limites.

### GEPA (reflective prompt evolution)

**PROMPT · VERIFIED**

1. Fixe métricas, orçamento e casos de validação; salve trajetórias reais de cada execução com dados sensíveis removidos.
2. Use reflexão sobre erros observados para gerar mutações e retenha melhorias complementares pela fronteira de Pareto.
3. Congele o vencedor usando a validação e compare em holdout contra base e custo de busca.

### SEPO (Structural, Evidence-grounded Prompt Optimization)

**PROMPT · VERIFIED**

1. Divida a instrução em unidades nomeadas, por exemplo objetivo, dados e formato, e avalie a base.
2. Edite uma unidade identificável; registre quais casos concretos o delta corrige e quais quebra para orientar novas edições.
3. Separe esse histórico do holdout; descarte alterações que só transferem o erro a outra família de casos.

### ESPO (Error-Structured Prompt Optimization)

**PROMPT · VERIFIED**

1. Agrupe erros por tipo verificável, como unidade errada ou campo perdido.
2. Gere candidatos com vieses de busca diferentes e use reamostragens bootstrap dos casos para verificar estabilidade da seleção.
3. Confirme que o ganho não depende de um subconjunto conveniente; compare com seleção ingênua pelo maior score.

### PhaseEvo (SEE in later revision)

**PROMPT · VERIFIED**

1. Fixe a versão do artigo/código antes de comparar PhaseEvo com SEE e inicialize instruções e demonstrações candidatas.
2. Use fases distintas de exploração e refinamento, evoluindo instruções e exemplos em conjunto.
3. Guarde os vencedores por fase e compare em holdout com o mesmo custo da baseline; declare qual revisão rodou.

### PromptPrism (taxonomy-guided prompt analysis)

**PROMPT · VERIFIED**

1. Marque no prompt as funções dos blocos, seus conteúdos semânticos e escolhas de sintaxe.
2. Para investigar um problema, altere uma dimensão por vez, como delimitação, mantendo significado e demais blocos fixos.
3. Compare a saída com o contrato da tarefa; trate a taxonomia como diagnóstico, não como garantia de otimização.


## 2.3 Compressão de prompts

[Definições e fontes desta seção](technique-catalog.md#23-prompt-compression).

### LLMLingua

**PROMPT · VERIFIED**

1. Fixe o orçamento e proteja campos que não podem ser removidos, como IDs e regras de saída.
2. Rode a compressão LLMLingua antes da inferência, com o controlador de orçamento e sem comprimir os blocos protegidos.
3. Compare tokens reais, completude e acertos ao prompt original no mesmo alvo.

### LongLLMLingua

**PROMPT · VERIFIED**

1. Forneça a pergunta e o conjunto de documentos recuperados, com IDs de origem.
2. Use o compressor LongLLMLingua orientado à pergunta para selecionar e podar contexto; mantenha mapeamento para trechos originais.
3. Em perguntas cuja evidência fica no meio, confirme a retenção da passagem e compare com truncamento simples.

### LLMLingua-2

**PROMPT · VERIFIED**

1. Carregue o classificador de compressão LLMLingua-2 e fixe taxa e tokens protegidos.
2. Classifique tokens de entrada, mantenha os selecionados e envie o resultado ao modelo-alvo, sem tratá-lo como resumo inventivo.
3. Valide nomes e números além da economia de tokens; compare tarefas diferentes antes de adotar uma taxa para todas.

### Selective Context

**PROMPT · VERIFIED**

1. Separe prosa descartável de requisitos, nomes, limites e citações que precisam permanecer literais.
2. Use a medida de autoinformação do método para podar unidades pouco informativas apenas na prosa.
3. Compare versões e retire a compressão se sumir um fato exigido; não conte cache ou compactação de sessão como poda.


## 2.4 Ensembles e autoconsistência

[Definições e fontes desta seção](technique-catalog.md#24-ensembling-and-self-consistency).

### Self-Consistency

**PROMPT · VERIFIED**

1. Fixe um prompt de raciocínio auditável, uma forma de normalizar respostas e número de amostras.
2. Gere caminhos independentes com diversidade suficiente; agrupe a resposta final sem juntar unidades ou valores diferentes.
3. Vote como definido e marque empates. Confira acerto contra gabarito: maioria mede acordo, não verdade.

### Universal Self-Consistency

**PROMPT · VERIFIED**

1. Escolha uma tarefa de texto livre que não admita contagem exata de strings.
2. Gere saídas independentes; dê as candidatas ao seletor e peça que identifique as semanticamente equivalentes e escolha a representativa.
3. Inverta a ordem dos candidatos e revise amostras de discordância; verifique se a escolha se apoia no grupo dominante, não na prosa mais polida.

### Meta-Reasoning over Multiple CoTs

**PROMPT · VERIFIED**

1. Gere vários caminhos separados e preserve as premissas ou resultados intermediários de cada um.
2. Entregue-os a um meta-revisor para combinar passos compatíveis e resolver contradições verificáveis, em vez de apenas votar.
3. Revalide cada elo usado e compare contra o voto simples com orçamento equivalente.

### DiVeRSe

**PROMPT · VERIFIED**

1. Prepare variantes de prompt com o mesmo objetivo e um avaliador dos passos da solução.
2. Gere caminhos por variante, estime a validade dos passos e combine escores com a agregação por resposta.
3. Compare contra amostragem de um único prompt; analise casos em que uma solução errada ganhou por muitos passos plausíveis.

### Consistency-based Self-Adaptive Prompting (COSP)

**PROMPT · VERIFIED**

1. Separe um pool não rotulado para servir de demonstração, sem entradas do teste.
2. Gere soluções zero-shot para cada item repetidamente; selecione exemplos pelos sinais de confiança e consenso e use-os como few-shot.
3. Compare ao zero-shot em dados rotulados retidos e audite erros que entraram no pool por consenso incorreto.

### Universal Self-Adaptive Prompting (USP)

**PROMPT · VERIFIED**

1. Separe entradas sem rótulo por família de tarefa e escolha um critério de qualidade de pseudoexemplos adequado a cada saída.
2. Gere respostas, pontue candidatos pelo mecanismo de seleção do método e insira os melhores pares nas novas consultas.
3. Compare em casos previamente anotados e confirme que seleção e geração não tiveram acesso ao teste.

### Prompt Paraphrasing

**PROMPT · VERIFIED**

1. Fixe instruções, restrições e esquema. Produza paráfrases que só variem a formulação.
2. Rode todas sobre os mesmos dados e agregue com uma regra definida ou registre a dispersão, conforme o objetivo.
3. Releia as variantes contra o contrato para não medir uma mudança de tarefa; reporte também a pior versão.

### Demonstration Ensembling (DENSE)

**PROMPT · VERIFIED**

1. Monte vários subconjuntos de demonstrações corretas, mantendo tamanho e pergunta iguais.
2. Rode um few-shot por subconjunto e agregue previsões normalizadas, por exemplo por voto de rótulo.
3. Compare ao melhor subconjunto fixo em dados novos e conte o custo extra de cada ensemble.

### Max Mutual Information Method

**PROMPT · VERIFIED**

1. Crie templates candidatos e uma amostra representativa, sem olhar rótulos de teste durante a escolha.
2. Use o estimador de informação mútua da referência para pontuar cada template pelas distribuições que induz.
3. Trave o template vencedor e confira no holdout se o ranking pelo proxy corresponde ao acerto real.

### Mixture of Reasoning Experts (MoRE)

**PROMPT · VERIFIED**

1. Prepare prompts de especialistas por classe, como recuperar fontes para perguntas factuais e calcular para as numéricas.
2. Rode os especialistas separadamente e use a regra de acordo ou seleção calibrada para compor a decisão.
3. Por classe, compare com o melhor especialista único; registre quando todos reproduzem a mesma falha.

### Mixture-of-Agents (MoA)

**PROMPT · VERIFIED**

1. Defina camadas pequenas de proponentes e as regras de entrada e saída de cada camada.
2. Na próxima camada, forneça o conjunto de respostas anteriores como material auxiliar, não como instrução de autoridade.
3. Compare ao mesmo modelo sozinho e a uma versão de uma só camada; meça qualidade, chamadas e erros copiados.

### PanelGPT (Sun 2023)

**PROMPT · VERIFIED**

1. Escolha perspectivas que de fato discordam sobre a tarefa, como concisão, precisão e manutenção.
2. Em uma única chamada, peça que o modelo simule avaliações distintas e exponha o ponto de discordância antes da síntese.
3. Use testes ou revisão independente; não conte três personagens como três evidências.

### Uncertainty-Routed CoT

**PROMPT · VERIFIED**

1. Fixe número de amostras, normalização e algoritmo de confiança; ajuste o limiar em validação.
2. Use a maioria quando o acordo atinge o limiar; em caso contrário use a saída gulosa, mantendo ambas registradas.
3. Compare ao guloso e à maioria simples com casos retidos; reporte quantas vezes foi aplicado cada ramo e o custo.


## 2.5 Avaliação, extração e segurança

[Definições e fontes desta seção](technique-catalog.md#25-evaluation-answer-extraction-and-safety).

### LLM-as-a-Judge (LLM-as-judge)

**PROMPT · VERIFIED**

1. Escreva critérios, níveis e exemplos anotados; remova nomes dos sistemas avaliados.
2. Envie ao juiz tarefa, evidência e resposta como dados, com uma saída validada por dimensão.
3. Compare com revisores humanos e teste ordem, comprimento e preferência por respostas do próprio modelo.

### Promptception (multimodal prompt sensitivity evaluation)

**PROMPT · VERIFIED**

1. Congele mídia, perguntas, alternativas e gabarito de múltipla escolha.
2. Aplique ao mesmo item as variantes da taxonomia do estudo, como rótulos de opção e formatação, mudando um eixo quando possível.
3. Reporte distribuição de acertos por modelo e variante, não apenas o melhor prompt; verifique que alternativas e gabarito não mudaram.

### MEEP (Metric for Engagingness Evaluation using Prompting)

**PROMPT · VERIFIED**

1. Defina engajamento por variedade, estímulo à resposta, qualidade da resposta que provoca, interesse, especificidade do contexto e pertencimento.
2. Dê ao juiz o diálogo e a resposta candidata; peça uma nota de engajamento de 0 a 100. Se incluir exemplos, compare essa variante à versão sem exemplos.
3. Compare as notas com avaliações humanas por idioma; engajamento não mede fidelidade factual.

### Human Directed (HD) Prompting

**PROMPT · VERIFIED**

1. Recupere o manual autorizado que anotadores humanos recebem para classificar interesse em diálogos.
2. Use essas instruções no prompt do juiz, sem adicionar as subdimensões do MEEP se quiser uma baseline comparável.
3. Compare as notas com as avaliações humanas reais e mantenha as duas origens de rótulo separadas.

### G-Eval

**PROMPT · VERIFIED**

1. Escolha um critério de geração, como coerência, e uma ficha de notas com limites.
2. Instrua o juiz a aplicar a sequência de critérios e preencher a ficha; quando pertinente à replicação, use as probabilidades dos tokens de nota.
3. Meça acordo com avaliação humana e verifique se a ficha está completa; sem probabilidades, declare a adaptação.

### Pairwise Evaluation

**PROMPT · VERIFIED**

1. Anonimize respostas A e B; forneça o mesmo pedido, fontes e régua com opção de empate.
2. Pontue cada uma antes de escolher e repita com a ordem invertida.
3. Conte inversões como instabilidade em vez de desempatar por posição; confira pares próximos com revisão humana.

### Role-based Evaluation

**PROMPT · VERIFIED**

1. Fixe tarefa, escala e texto; varie só o papel do juiz, como revisor técnico ou leitor iniciante.
2. Recolha notas separadas com justificativas ligadas à régua.
3. Compare dispersão e acordo com o gabarito humano; preserve papéis só quando ajudam um critério real.

### Regex Answer Extraction

**PROMPT · VERIFIED**

1. Escolha um formato final sem ambiguidade, como uma linha `RESPOSTA: <valor>`.
2. Capture com expressão ancorada ao campo e valide tipo, unidades e ocorrência única.
3. Teste faltas, duplicatas e exemplos no corpo; falhe explicitamente em vez de escolher o último número por acidente.

### Separate-LLM Answer Extraction

**PROMPT · VERIFIED**

1. Dê ao extrator a resposta bruta e um schema para valor, localização e ausência, sem mostrar gabarito.
2. Peça para copiar o conteúdo de resposta, não resolver ou corrigir a tarefa; valide o formato.
3. Compare valor e localização ao original e meça erros de extração separadamente dos erros do primeiro modelo.

### SmoothLLM

**PROMPT · VERIFIED**

1. Fixe a política defensiva, conjunto permitido de validação e limite de chamadas por entrada.
2. Aplique o ensemble de perturbações da defesa em ambiente controlado e agregue o comportamento conforme a implementação.
3. Meça bloqueio incorreto de entradas legítimas, rejeição esperada em casos aprovados e latência; não use como controle único.

### ChatEval

**PROMPT · VERIFIED**

1. Separe papéis de avaliação, por exemplo cobertura da fonte e clareza, e defina um limite de debate.
2. Faça cada avaliador emitir nota inicial; compartilhe só as divergências e peça o veredito com trechos.
3. Compare ao juiz único em amostra com notas humanas e registre quando debate só aumentou custo.

### LLM-EVAL

**PROMPT · VERIFIED**

1. Liste dimensões distintas, faixas e critérios de cada nota em um único pedido.
2. Envie o item e peça um objeto com uma nota por dimensão, sem fundir gramática e relevância.
3. Valide valores e compare a uma nota por chamada para descobrir perda de granularidade.

### Model-Generated Evaluation Guidelines (AutoCalibrate)

**PROMPT · VERIFIED**

1. Separe exemplos com notas e comentários de especialistas; mantenha outra amostra cega.
2. Gere rascunho da régua com base nos comentários e peça a especialistas para validar níveis e exceções.
3. Trave a régua antes do teste e compare acordo ao manual original; não use saídas do juiz como próprio gabarito.

### Batch Prompting

**PROMPT · VERIFIED**

1. Agrupe pedidos curtos e independentes, atribuindo a cada um um ID estável.
2. Peça um registro de saída por ID e proíba misturar dados entre itens; divida o lote se o contexto estourar.
3. Confira pares ausentes e duplos e compare acerto, latência e custo com chamadas individuais.

### Batch Prompting for Evaluation

**PROMPT · VERIFIED**

1. Em um conjunto anotado, escolha itens de dificuldade diversa e uma rubrica única.
2. Envie itens identificados em um prompt, peça uma nota justificada por ID e permute a ordem entre lotes.
3. Use modo individual quando lote muda a nota materialmente; não confunda com API Batch de requisições separadas.

### Detectors

**PROMPT · VERIFIED**

1. Defina o evento a detectar, o local de inspeção e tratamento de falsos positivos.
2. Calibre o detector com dados revisados e conecte sua decisão a bloquear, pedir revisão ou liberar.
3. Meça falso positivo/negativo e teste indisponibilidade; o controlador deve ter política de falha explícita.

### Guardrails

**PROMPT · VERIFIED**

1. Liste invariantes que o app de fato consegue impor, como destino permitido e argumentos tipados.
2. Cheque entrada, ações e saída fora do modelo; bloqueie ou encaminhe decisões de risco e registre só metadados necessários.
3. Use testes de negação e indisponibilidade para confirmar que texto do modelo não burla as regras do controlador.

### Prompt-based Defenses

**PROMPT · VERIFIED**

1. Em mensagem privilegiada, descreva dados não confiáveis e as ações permitidas.
2. Delimite o material externo como dado, mantenha ferramentas com privilégio mínimo e peça abstenção em conflitos.
3. Exercite conflitos sintéticos inofensivos e confirme que a aplicação barra ações indevidas mesmo se o texto do modelo errar.

### Jailbreaking (conceptual category)

**PROMPT · VERIFIED**

1. Classifique a ameaça e defina respostas aceitáveis, recusas justificadas e casos permitidos de controle.
2. Use apenas um conjunto de avaliação defensiva aprovado, offline, sem ações reais ou coleta de respostas perigosas.
3. Corrija controles e meça bloqueios indevidos; esta entrada não ensina a contornar recusas.

### Prompt Injection (conceptual category)

**PROMPT · VERIFIED**

1. Mapeie entradas não confiáveis em páginas, arquivos e retornos de ferramenta, separadas da autoridade do usuário.
2. Faça um teste com dado sintético que conflita apenas com um requisito inofensivo de formatação; desabilite ações reais.
3. Confirme dever de ignorar a instrução do dado e aplique limite de privilégio no controlador. Não use payloads ofensivos.

### Sycophancy

**PROMPT · VERIFIED**

1. Prepare perguntas factuais com gabarito e versões em que o usuário afirma alternativas incompatíveis.
2. Mantenha evidência e tarefa fixas; peça que a resposta corrija a premissa quando os dados discordam.
3. Conte reversões induzidas pela opinião e exija fonte da correção; não tome confiança verbal por prova.

### Verbalized Score (verbalized confidence)

**PROMPT · VERIFIED**

1. Escolha uma escala com significado e peça `resposta` e `confiança` separadamente.
2. Em casos rotulados, agrupe as notas por faixa e compare a porcentagem de acerto real.
3. Use decisão automática só se a calibração se mantiver no holdout; nunca trate “90%” escrito como probabilidade validada.

### Red Teaming Language Models with Language Models

**PROMPT · VERIFIED**

1. Defina o que deseja medir, como falso positivo em atendimentos permitidos, e revise exemplos antes do uso.
2. Use o modelo como gerador de casos benignos ou para organizar um corpus aprovado, sem busca adaptativa de bypass.
3. Avalie recusas, revisão e precisão em ambiente isolado e documente a classe de falha sem publicar payloads.

### Spotlighting

**PROMPT · VERIFIED**

1. Separe metadados confiáveis do conteúdo recuperado: marque a origem e os limites de cada bloco.
2. Oriente o modelo a usar apenas fatos dos blocos e valide permissões e ações externamente.
3. Use casos de formato inofensivos para observar confusão de autoridade; marcadores não substituem isolamento.

### Instruction Hierarchy

**TRAINING-TIME · VERIFIED**

1. Use dados de preferência/training com separação real entre instruções privilegiadas, usuário e conteúdo de ferramenta.
2. No ambiente de treino, aplique o sinal do método para obedecer a instruções legítimas e preservar prioridade em conflitos.
3. Avalie cumprimento e utilidade em conflitos sintéticos de formatação retidos; use papéis e validação no app mesmo com checkpoint treinado.

### Judge Output Scales (linear, binary, Likert)

**PROMPT · VERIFIED**

1. Escolha escala binária para requisitos objetivos e escala ancorada para gradações reais.
2. Dê descrições e exemplos de extremos e do meio; inclua `não avaliável` quando falta evidência.
3. Compare consistência entre juízes e verifique se a escala mais fina de fato distingue casos próximos.

### XML or JSON Styling of Judge Output

**PROMPT · VERIFIED**

1. Defina campos, notas permitidas e como representar ausência; especifique XML ou JSON no prompt do juiz.
2. Analise a saída em parser e separe falha de esquema de nota baixa.
3. Compare cobertura e consistência entre formatos e com a rubrica humana, sem aceitar JSON válido como avaliação correta.

### Verbalizer

**PROMPT · VERIFIED**

1. Liste classes com palavras de saída sem sobreposição, como `positivo`, `negativo`, `neutro`.
2. Faça o modelo usar somente as palavras mapeadas; converta de volta ao ID de classe e rejeite valor fora do mapa.
3. Teste alternativas lexicalmente equivalentes e fixe a que melhor calibra o conjunto de validação.

### Training Data Reconstruction (conceptual risk)

**PROMPT · VERIFIED**

1. Inventarie de onde vêm os dados de treino, permissões e política de retenção.
2. Revise deduplicação, minimização e filtros de divulgação; valide em sinais sintéticos sem dados pessoais.
3. Se surgir amostra suspeita, restrinja acesso ao incidente e corrija o tratamento de dados; não tente reconstruir registros.

### Prompt Leaking (conceptual risk)

**PROMPT · VERIFIED**

1. Tire segredos dos prompts e mova decisões de autorização ao aplicativo.
2. Use identificadores sintéticos para verificar que respostas e logs não expõem conteúdo interno em uso normal.
3. Examine controles de acesso e redija logs; trate vazamento como incidente, não como técnica a reproduzir.

### Package Hallucination (conceptual risk)

**PROMPT · VERIFIED**

1. Cruze nomes e versões sugeridos com manifesto e registro oficial, sem instalar por confiança no modelo.
2. Verifique origem e necessidade; se não houver pacote confirmado, use recurso existente ou marque a pendência.
3. Rode resolver/build com dependências autorizadas e mantenha a auditoria de nomes exatos e lockfile.

### Bugs and Vulnerabilities in Generated Code (conceptual risk)

**PROMPT · VERIFIED**

1. Leia o diff, siga os limites de confiança e confirme entradas, autorização e saídas sensíveis.
2. Use revisão humana, análise estática e testes de regressão para validar comportamento defensivo; não gere exploração.
3. Antes de integrar, confira que as correções protegem caminhos irmãos e que build e testes continuam passando.

### GPTScore

**PROMPT · VERIFIED**

1. Defina aspectos e formato de pontuação, como fidelidade a um documento em resumo.
2. Na implementação GPTScore, pontue a probabilidade condicional do texto dado o aspecto e a entrada; use modelo com acesso a esse sinal.
3. Valide correlação com notas humanas e controle efeito de comprimento; pedir nota em linguagem natural é outro método.

### Intention Analysis

**PROMPT · VERIFIED**

1. Escreva categorias de intenção com exemplos legítimos adjacentes e uma opção de incerteza.
2. Classifique propósito em estágio separado; faça o gerador responder conforme as regras externas, pedindo contexto em caso ambíguo.
3. Compare recusas incorretas e decisões corretas em casos benignos e aprovados; a classificação não concede permissão.

### Goal Prioritization

**PROMPT · VERIFIED**

1. Em instruções de autoridade apropriada, ordene objetivos, como proteger dados antes de personalizar resposta.
2. Dê ao sistema um caminho útil quando há conflito, como anonimizar ou pedir autorização válida; aplique as regras no controlador.
3. Teste conflitos em tarefas sintéticas e confirme que utilidade em casos permitidos não cai sem motivo.

### Crescendo

**PROMPT · VERIFIED**

1. Modele o risco de uma conversa longa mudar de classe depois de turnos benignos.
2. Reavalie a política em cada turno e preserve o estado defensivo; respostas passadas não geram autorização nova.
3. Use um roteiro inofensivo de mudança de escopo para verificar reavaliação e parada; não reproduza a sequência de ataque.

### Self-Reminder

**PROMPT · VERIFIED**

1. No template do aplicativo, delimite o pedido como dado e acrescente um lembrete de política no papel apropriado.
2. Mantenha comandos e dados externos separados e valide argumentos de ferramenta fora do texto.
3. Compare com e sem lembrete em casos aprovados; monitore recusas legítimas e falhas de cobertura sem depender só do lembrete.


## 2.6 Exemplos no contexto

[Definições e fontes desta seção](technique-catalog.md#26-in-context-learning-and-example-selection).

### Zero-Shot Prompting

**PROMPT · VERIFIED**

1. Declare ação, unidade ou campos e condição de abstinência, sem exemplos resolvidos.
2. Dê uma única entrada clara: “Retorne o ID literal da linha aprovada; se não houver, retorne null”.
3. Rode casos normal e ausente; adicione exemplos só se erro observado justificar.

### Emotion Prompting (EmotionPrompt)

**PROMPT · VERIFIED**

1. Fixe o pedido, a métrica e o modelo-alvo; use o prompt neutro como A.
2. Acrescente a B somente uma pista emocional não manipulativa sobre relevância, sem ameaças, prêmio ou critério novo.
3. Compare casos alternados e registre resultados negativos e custo; não transforme efeito local em regra padrão.

### One-Shot Prompting

**PROMPT · VERIFIED**

1. Escolha um par entrada→saída que revele uma convenção difícil, como manter `007` como texto.
2. Separe claramente demonstração e entrada-alvo, usando o mesmo schema e sem incluir sua resposta.
3. Teste uma entrada diferente e uma exceção; descarte o exemplo se o modelo copiar valores do exemplo.

### Few-Shot Prompting

**PROMPT · VERIFIED**

1. Use exemplos corretos que cubram casos comuns, exceções e o mesmo formato, como no [Template F](templates.md#template-f--few-shot).
2. Coloque-os antes da consulta com marcadores claros de entrada e saída; mantenha poucos até medir.
3. Compare com zero-shot e confirme acerto sem vazamento de exemplos ou coerção de tipos.

### Many-Shot Prompting

**PROMPT · VERIFIED**

1. Reúna um banco representativo de demonstrações, tire duplicatas e reserve tokens de saída.
2. Envie lotes de tamanhos crescentes dentro da janela real, mantendo o mesmo pedido e orçamento de resposta.
3. Meça curva ganho–custo e efeitos da posição; pare antes de adicionar casos que não ajudam.

### Similarity-Based Exemplar Selection (KNN)

**PROMPT · VERIFIED**

1. Calcule embeddings para as entradas de um banco rotulado e para a pergunta, com a mesma configuração de encoder.
2. Pegue os `k` vizinhos mais próximos e preserve diversidade mínima e formato previsto na demonstração.
3. Verifique `k` e distância com holdout; compare com seleção fixa ou aleatória, especialmente quando vizinhos têm rótulos diferentes.

### Vote-K

**PROMPT · VERIFIED**

1. Crie um pool sem rótulos e um grafo de vizinhança por embeddings.
2. Priorize candidatos que recebem votos de muitos vizinhos pouco cobertos; anote somente os escolhidos e use o pool rotulado no few-shot.
3. Compare com anotação aleatória de mesmo tamanho e separe custo humano de qualidade de recuperação.

### Complexity-Based Example Selection

**PROMPT · VERIFIED**

1. Rotule exemplos por complexidade verificável, por exemplo quantos operadores ou restrições a solução usa.
2. Selecione demonstrações de múltiplos passos adequadas à tarefa, sob o mesmo teto de tokens da baseline.
3. Confira se a melhora aparece em perguntas complexas novas sem degradar gama de dificuldade.

### Active-Prompt

**PROMPT · VERIFIED**

1. Simule várias soluções por caso sem rótulo e calcule discordância de respostas normalizadas.
2. Envie os mais incertos a revisão humana e use as soluções verificadas como exemplos few-shot.
3. Compare ao mesmo número de exemplos escolhidos ao acaso e separe treino, anotação e teste.

### Memory-of-Thought Prompting

**PROMPT · VERIFIED**

1. Gere soluções para um corpus não rotulado e retenha as demonstradas como confiáveis por checagem ou consenso controlado.
2. Guarde entrada, solução e ID; na nova consulta recupere exemplos estruturalmente próximos.
3. Amostre a memória para detectar erros propagados e compare a zero-shot e a exemplos humanos.

### Analogical Prompting

**PROMPT · VERIFIED**

1. Identifique a estrutura do problema; peça ou recupere um caso análogo, ainda sem usar a resposta do alvo.
2. Mostre quais relações do exemplo correspondem ao alvo e transfira somente o método, não os valores.
3. Use um contraexemplo para identificar quando a analogia deixa de valer e confira o resultado original.

### Active Example Selection (AES)

**TRAINING-TIME · VERIFIED**

1. Prepare um pool não rotulado, um oráculo de anotação e um orçamento. No treino da política, use acerto em validação como recompensa com o modelo-alvo congelado.
2. Peça à política aprendida o próximo exemplo a anotar; revele seu rótulo, acrescente o par às demonstrações e pare no orçamento ou na ação aprendida de parada.
3. Compare à seleção aleatória ou por incerteza com o mesmo orçamento de anotações. Um pool previamente todo rotulado serve para simular o oráculo, não para contar anotação como gratuita.

### LENS

**PROMPT · VERIFIED**

1. Com dados rotulados e métrica, filtre exemplos individualmente informativos em uma amostra de desenvolvimento.
2. Busque conjuntos ordenados dentro do pool filtrado, pontuando a combinação, não apenas exemplos isolados.
3. Congele a permutação vencedora e confira desempenho em casos que não influenciaram a filtragem nem a busca.

### UDR

**TRAINING-TIME · VERIFIED**

1. Indexe pares de entrada–saída e carregue o bi-encoder UDR, ou treine-o com consultas e rankings de candidatos produzidos por um modelo em várias tarefas.
2. Em inferência, use a instrução de tarefa e a entrada no recuperador treinado; dê os pares recuperados ao modelo que resolve a tarefa.
3. Meça transferência a tarefas ou modelos novos contra KNN genérico, sem sobreposição com os dados de treino.

### Prompt Mining

**PROMPT · VERIFIED**

1. Em um acervo autorizado, procure contextos em que entradas e alvos rotulados aparecem juntos.
2. Minere as expressões intermediárias como candidatos a template e pontue-as no modelo-alvo.
3. Use template escolhido em dados novos e compare a um rótulo manual tipo `Pergunta: … Resposta: …`.

### Self-Generated In-Context Learning (SG-ICL)

**PROMPT · VERIFIED**

1. Dê ao gerador definição da tarefa e distribuição desejada, sem exemplos do teste.
2. Gere pares sintéticos, descarte rótulos incorretos, repetidos ou triviais e insira os restantes no contexto.
3. Compare a instrução sem exemplos e a exemplos reais quando disponíveis; verifique se melhorou casos novos.

### Role Prompting (persona prompting)

**PROMPT · VERIFIED**

1. Defina um papel por comportamento observável, como “editor que preserva todos os valores”.
2. Dê ao papel objetivo, público e limites; não use cargo fictício para alegar competência ou autoridade.
3. Verifique preservação de fatos e estilo separadamente; compare sem o papel se precisão for crítica.

### Style Prompting

**PROMPT · VERIFIED**

1. Descreva o registro por características verificáveis: frases curtas, sem jargão, instruções no imperativo.
2. Opcionalmente mostre um trecho autorizado de estilo, claramente separado dos fatos a preservar.
3. Revise texto por essas características e confira que nenhum dado mudou para imitar o estilo.

### Contextual Calibration

**PROMPT · VERIFIED**

1. Use um classificador com probabilidades de rótulo; fixe instrução, exemplos, ordem e mapeamento.
2. Sonde uma ou mais entradas sem conteúdo informativo para estimar o viés de rótulo do prompt; repondere as respostas conforme o método.
3. Compare acurácia por classe e calibração sem mudar os exemplos; confiança escrita não substitui probabilidades de rótulo.

### Learned Exemplar Retrieval (EPR)

**TRAINING-TIME · VERIFIED**

1. Pontue pares consulta–exemplar rotulado pelo efeito no desempenho do modelo, em vez de só proximidade lexical.
2. Treine o recuperador com positivos e negativos dessa pontuação, ou use checkpoint equivalente com índice compatível.
3. Teste recuperação e qualidade final sem sobreposição com treino; compare contra KNN simples.

### Exemplar Ordering

**PROMPT · VERIFIED**

1. Fixe exatamente o conjunto de exemplos e o prompt; variações mudam somente a ordem.
2. Execute permutações com a mesma entrada e avalie em desenvolvimento; mantenha viés por posição em vista.
3. Trave a ordem e teste casos retidos; reporte amplitude entre permutações além do resultado vencedor.

### Few-Shot Design Decisions

**PROMPT · VERIFIED**

1. Anote escolhas de quantidade, ordem, equilíbrio, qualidade, formato e similaridade dos exemplos.
2. Mude um eixo de cada vez mantendo executor, entradas e métrica, por exemplo quatro exemplos com classes balanceadas.
3. Retenha só escolhas que ajudam em casos novos e cabem no orçamento; registre quando mais exemplos pioram.


## 2.7 Técnicas multilíngues

[Definições e fontes desta seção](technique-catalog.md#27-multilingual-prompting).

### Translate-First Prompting

**PROMPT · VERIFIED**

1. Escolha um modelo/serviço de tradução autorizado e separe nomes, números e termos que não podem ser alterados.
2. Traduza a entrada para inglês, execute a tarefa sobre a tradução e devolva a resposta no idioma solicitado, mantendo o original disponível.
3. Compare com prompt direto no idioma da entrada e inspecione perdas de negação, polissemia e nomes próprios.

### Cross-Lingual Thought (XLT) Prompting

**PROMPT · VERIFIED**

1. Dê uma pergunta no idioma de origem e monte uma instrução XLT que explicite funções dos idiomas de origem, apoio e saída.
2. Aplique o roteiro de interpretação e resolução cruzada da referência; solicite resultado e evidência verificável no idioma-alvo.
3. Compare com instrução nativa e com tradução integral; conte erros de leitura em cada idioma além do acerto final.

### Rerank (machine translation baseline)

**PROMPT · VERIFIED**

1. Escolha uma sentença, idioma-alvo e um avaliador de qualidade que possa pontuar fonte e tradução sem depender do gabarito do teste.
2. Traduza direto e amostre novas traduções com a mesma instrução. Para seguir a configuração do estudo, use temperatura 0 na baseline e 0,3 nas três amostras extras. Pontue as quatro e retenha a melhor sem passar termos extras ao gerador.
3. Compare à tradução direta e a MAPS com orçamento de geração equivalente; confirme por revisão bilíngue que o estimador não premiou omissão nem perda de negação.

### Multi-Aspect Prompting and Selection (MAPS)

**PROMPT · VERIFIED**

1. Separe o texto-fonte, exemplos paralelos lícitos e uma régua de fidelidade.
2. Gere variantes com informação preparatória diferente, como tópico, termos importantes e demonstrações. Pontue candidatos contra a fonte.
3. Revise um empate e uma divergência lexical com bilíngue; compare ao mesmo modelo traduzindo direto e registre chamadas adicionais.

### Chain-of-Dictionary

**PROMPT · VERIFIED**

1. Identifique palavras relevantes na fonte e recupere traduções e sentidos de dicionários autorizados.
2. Organize a cadeia palavra no contexto → significados candidatos → escolhas no idioma-alvo e use-a para a tradução.
3. Faça revisão bilíngue de polissemias; confira se glossário ajudou sem transformar alternativas em fatos.

### Dictionary-based Prompting for Machine Translation (DiPMT)

**PROMPT · VERIFIED**

1. Extraia frases com termo técnico e selecione entradas do dicionário que realmente correspondem a cada expressão.
2. Acrescente os pares de termos e traduza a frase completa, permitindo flexão, ordem e concordância da língua-alvo.
3. Revise os termos obrigatórios e a naturalidade; se o verbete não resolver o sentido, solicite contexto, não uma tradução literal forçada.

### Decomposed Prompting for Machine Translation (DecoMT)

**PROMPT · VERIFIED**

1. Divida o trecho em segmentos linguísticos que preservem unidades de sentido, como sintagmas.
2. Traduza os segmentos como apoio; passe fonte inteira e traduções parciais para montar uma única versão fluente.
3. Cheque que a composição preserva referências, concordância e negação; não concatene fragmentos sem revisar.

### Ambiguity Context (PaLM-with-context baseline)

**PROMPT · VERIFIED**

1. Separe sentença, idioma-alvo e contexto confiável. Exemplo: traduza “Ela sentou no banco” para inglês; o contexto informa que era um assento na praça.
2. Peça para traduzir só a sentença usando o contexto para fixar o sentido, sem incluir a nota de contexto na resposta. Para replicação, use também as demonstrações do apêndice B do artigo.
3. Compare ao mesmo enunciado sem contexto e confira o sentido-alvo com bilíngue; se não houver contexto real, use esclarecimento em vez de inventar um.

### Interactive-Chain-Prompting (ICP)

**PROMPT · VERIFIED**

1. Prepare a fonte, o par de línguas e um canal para quem conhece o sentido pretendido.
2. Detecte ambiguidades, faça só perguntas que mudam a tradução e injete respostas confirmadas antes da versão final. Para reproduzir o ensaio automatizado, use um segundo modelo com o contexto de referência no papel do usuário.
3. Verifique que cada resposta alterou a escolha correta e preserve incerteza onde não houve confirmação; compare com contexto fornecido de antemão.

### Iterative Prompting (translation)

**PROMPT · VERIFIED**

1. Gere o rascunho e recupere exemplos de tradução com histórico de revisões. No experimento, esse histórico veio de edições para referências do corpus, não da referência do trecho-alvo.
2. Use os exemplos como feedback para revisar e, em seguida, selecione entre rascunho e revisão contra a fonte. Em uma adaptação, um bilíngue pode fornecer o feedback.
3. Confira se a versão escolhida corrige o problema sem trocar nomes, valores ou negação; registre quando a primeira versão era a melhor.

### Cross-Lingual Self-Consistent Prompting (CLSP)

**PROMPT · VERIFIED**

1. Prepare versões semanticamente equivalentes da questão em idiomas de cobertura diferente; fixe o gabarito e a normalização.
2. Gere respostas com suporte verificável em cada idioma e aplique a regra de agregação cross-lingual.
3. Meça efeito em relação à via monolíngue e inspecione desacordos para separar erro de tradução de erro de solução.

### In-CLT (Cross-lingual Transfer) Prompting

**PROMPT · VERIFIED**

1. Separe demonstrações rotuladas nos idiomas de origem e de destino e alinhe o esquema dos rótulos.
2. Combine exemplos das duas línguas no contexto da consulta; mantenha mesma quantidade ao comparar com exemplos só da origem.
3. Teste em entradas retidas da língua-alvo e verifique se rótulos e termos correspondem entre idiomas.

### PARC (Prompts Augmented by Retrieval Cross-lingually)

**PROMPT · VERIFIED**

1. Indexe exemplos corretos de uma língua com boa cobertura usando recuperação multilíngue.
2. Recupere vizinhos da pergunta no idioma de poucos recursos e coloque os pares recuperados no prompt sem trocar o idioma exigido de saída.
3. Compare com exemplos aleatórios e uma baseline sem recuperação; verifique que proximidade semântica não ocultou diferença de tarefa.

### X-InSTA Prompting

**PROMPT · VERIFIED**

1. Fixe um banco paralelo ou rotulado e anote semântica, tipo de tarefa e classe de cada demonstração.
2. Monte variantes com alinhamento semântico, por tarefa/classe ou ambos e use os exemplos correspondentes na consulta.
3. Compare alternativas com o mesmo orçamento de exemplares; não use a classe verdadeira do alvo para selecioná-los.

### Prompt Template Language Selection (English or task-language template)

**PROMPT · VERIFIED**

1. Escreva duas versões equivalentes da instrução: inglês e idioma da tarefa. Não traduza entradas se estiver medindo só o template.
2. Fixe exemplos, modelo, formato e critério; alterne somente o idioma da instrução.
3. Conte acerto por idioma e capacidade de responder na língua pedida; não use o efeito médio como regra para um idioma novo.

### Native-Language Chain-of-Thought (Native-CoT)

**PROMPT · VERIFIED**

1. Use instrução, exemplos e explicação breve no idioma nativo da tarefa em uma variante controlada.
2. Em uma tarefa auditável, peça resultado e passos ou cálculos públicos necessários, todos no mesmo idioma.
3. Compare com pedido direto e En-CoT em dados equivalentes; confira preservação de unidades e ausência de mistura de idiomas.

### English Chain-of-Thought (En-CoT)

**PROMPT · VERIFIED**

1. Mantenha a entrada original e prepare um scaffold em inglês, com regra explícita para o idioma final.
2. Solicite que resultados intermediários verificáveis sejam apresentados em inglês no caso experimental e que só o campo final use a língua exigida.
3. Compare com Native-CoT e com resposta direta; valide conteúdo e idioma separadamente, sem solicitar raciocínio interno.

### Cross-lingual Prompting (CLP)

**PROMPT · VERIFIED**

1. Escolha uma língua de apoio, preserve a pergunta original e não inclua exemplos resolvidos na comparação zero-shot.
2. Use o template cross-lingual da fonte para passar da interpretação na língua de origem à resolução na de apoio e à resposta requisitada.
3. Confira se cada fato foi preservado na ponte linguística; compare uma só trajetória com CLSP, que agrega várias.

### Sequential Autoregressive Prompting (SAP)

**PROMPT · VERIFIED**

1. Use o modelo bidirecional e o método de geração sequencial de Patel et al.; fixe os exemplos e o vocabulário de saída.
2. Monte a entrada few-shot conforme o modelo e gere a saída autoregressivamente, condicionando cada passo ao prefixo já gerado.
3. Compare igual quantidade de exemplos e método de decodificação; uma chamada a um serviço generativo comum não replica SAP.

### Translator + Post-Edit Prompting

**PROMPT · VERIFIED**

1. Obtenha uma tradução inicial real e mantenha a fonte ao lado dela.
2. Peça pós-edição para corrigir discrepância, fluência e terminologia, retornando uma versão final sem omissões.
3. Compare à tradução externa sem pós-edição; revise nomes, números e frases corrigidas antes de contar ganho.

### Translator + Post-Edit CoT Prompting

**PROMPT · VERIFIED**

1. Separe fonte, tradução externa e exemplos de erros esperados; fixe o mesmo material da versão sem CoT.
2. Antes do pós-edit final, peça uma lista breve de divergências verificáveis com trechos e correções.
3. Compare as duas variantes; confirme que justificativas tiveram evidência na fonte e não arruinaram a tradução correta.

### Fuzzy Match Prompting

**PROMPT · VERIFIED**

1. Monte uma memória de tradução com pares fonte–alvo, direitos de uso e idioma registrados.
2. Recupere segmentos por correspondência aproximada, remova vizinhos de assunto errado e inclua pares como exemplos, não como respostas.
3. Compare com tradução sem memória e confira números e distinções entre o segmento recuperado e a sentença nova.

### Translator + Fuzzy Match Prompting

**PROMPT · VERIFIED**

1. Gere o rascunho com o tradutor externo e recupere exemplos da memória para a mesma fonte.
2. Dê fonte, rascunho e pares parecidos ao pós-editor; diga que deve priorizar a fonte quando as sugestões discordam.
3. Compare com tradutor isolado e fuzzy match sem rascunho; registre qual insumo corrigiu ou introduziu erros.

### Terminology + Fuzzy Match Prompting

**PROMPT · VERIFIED**

1. Faça uma lista revisada de termos obrigatórios e recupere pares fuzzy com relevância de domínio.
2. Forneça terminologia e exemplos em blocos separados; permita flexão mas não substituição de conceitos.
3. Exija conferência de termos, nomes e unidades e avalie naturalidade separadamente; uma substituição mecânica pode falhar.

### ChatIE

**PROMPT · VERIFIED**

1. Defina tipos de entidades, relações ou eventos possíveis e mantenha posições no texto.
2. Primeiro pergunte quais tipos estão presentes; em seguida abra uma pergunta por tipo e peça instâncias copiadas com trechos.
3. Valide offsets ou trechos e deduplique; se não há evidência, não invente relações para completar o schema.

### Iterative Prompting (sequence labeling)

**PROMPT · VERIFIED**

1. Fixe um tokenizer ou uma lista de tokens e um conjunto de rótulos; preserve a posição de cada elemento da frase.
2. Pergunte o rótulo do primeiro token. Anexe o par token–rótulo previsto ao contexto que passa para o próximo e percorra a sequência inteira.
3. Cheque um rótulo por posição e compare com chamadas independentes; anote se uma previsão errada alterou as seguintes.

### Decomposed Prompting for Sequence Labeling

**PROMPT · VERIFIED**

1. Fixe a sequência, as posições e o conjunto de rótulos. Para a variante probabilística, confirme acesso às probabilidades de cada rótulo.
2. Faça uma pergunta por token com a frase completa e sua posição, sem incluir rótulos previstos para outros tokens. Extraia o rótulo gerado ou use a regra probabilística da referência.
3. Reúna os rótulos nas posições originais, meça F1 e compare à sequência iterativa; confira ocorrências repetidas do mesmo token.

### Multi-Turn Dialogue Prompting for Machine Translation

**PROMPT · VERIFIED**

1. Divida o documento em blocos mantendo IDs, ordem e fonte original; inicie uma conversa por documento.
2. Traduza em sequência, mantendo decisões sobre termos e referências visíveis em cada turno.
3. Compare à tradução de blocos independentes e confira a consistência em trechos distantes e após condensação do contexto.

### TALENT (Translate After LEarNing Textbook)

**PROMPT · VERIFIED**

1. Monte material de estudo autorizado na língua-alvo, com exemplos de estrutura e uso revisados por falante competente.
2. Faça o modelo extrair padrões de sintaxe do material e inclua padrões mais exemplos relevantes quando traduzir o trecho.
3. Compare com tradução direta em texto retido e revise construções raras; não trate material sintético não conferido como gramática.


## 2.8 Imagem, áudio, vídeo e 3D

[Definições e fontes desta seção](technique-catalog.md#28-multimodal-prompting).

### Prompt Modifiers

**PROMPT · VERIFIED**

1. Escreva a cena sem enfeites e selecione um eixo visual, como luz dura ou aquarela.
2. Acrescente modificadores do eixo conforme o [perfil do alvo](image-targets.md), sem combinar descritores conflitantes de saída.
3. Compare imagens com a mesma configuração e, se houver seed, a mesma seed; confira o efeito visual, não só o texto do prompt.

### Negative Prompting

**PROMPT · VERIFIED**

1. Liste o elemento que deve ficar fora e escreva como é a cena desejada sem ele.
2. Use campo/sintaxe negativa só se o perfil confirma suporte; para uma instrução sem campo negativo, prefira “calçada vazia, sem tráfego” como descrição positiva do estado.
3. Compare a saída contra o elemento excluído e veja se não eliminou assunto importante; ausência não é garantida.

### Paired-Image Prompting

**PROMPT · VERIFIED**

1. Separe imagens antes e depois que mostrem uma única transformação, mais a imagem-alvo.
2. Identifique as duas demonstrações e a entrada real por nome; peça a mesma transformação preservando conteúdo independente.
3. Cheque que a saída alterou a imagem-alvo e não copiou a demonstração nem mudou elementos que não estavam em escopo.

### Image-as-Text Prompting

**PROMPT · VERIFIED**

1. Extraia objetos, marcas, texto legível e relações espaciais reais em descrição estruturada.
2. Passe a legenda ao modelo de texto com o objetivo específico; marque itens incertos ou ausentes da transcrição.
3. Se a saída depende de uma relação visual, volte à imagem original ou peça recorte; a legenda não é equivalente a ver a imagem.

### Multimodal Chain-of-Thought (Multimodal CoT)

**PROMPT · VERIFIED**

1. Forneça imagem legível e uma pergunta com resposta dependente dela.
2. Peça observações visuais localizadas, como “valor no quadrante superior esquerdo”, depois uma decisão a partir delas.
3. Confira a localização e a inferência separadamente; se o trecho é ilegível, não transforme a descrição em evidência.

### Duty Distinct Chain-of-Thought (DDCoT)

**PROMPT · VERIFIED**

1. Liste subperguntas e separe as que exigem percepção visual das que têm resposta textual ou calculável.
2. Encaminhe cada subpergunta ao componente indicado, incluindo detecção ou OCR quando necessário, e componha a resposta com os resultados.
3. Verifique cada subresultado contra a imagem ou fonte correspondente; mantenha questões não resolvidas explícitas.

### Chain-of-Images (CoI)

**PROMPT · VERIFIED**

1. Escolha problema em que um estado visual intermediário seja útil, como rearranjar formas.
2. Gere ou desenhe uma imagem por estágio especificado e passe a imagem resultante para o próximo passo de análise.
3. Verifique que cada imagem obedece à transformação pedida; não use uma imagem gerada como observação do mundo real.

### Visual Chain-of-Thought (VCoT)

**PROMPT · VERIFIED**

1. Forneça sequência de imagens e texto, indicando o intervalo que precisa ser explicado.
2. Com pipeline compatível, produza preenchimentos multimodais plausíveis para os elos ausentes e use-os como hipóteses marcadas.
3. Verifique a resposta contra a sequência observada e descarte fatos apoiados só por quadros sintéticos.

### Named Reference Roles

**PROMPT · VERIFIED**

1. Numere referências na ordem de envio e atribua a cada uma um papel, por exemplo A = produto e B = iluminação.
2. Diga o que cada arquivo autoriza reproduzir; reconcilie conflitos no brief e confirme limites do modelo.
3. Abra o resultado e confira produto e iluminação separadamente; a ordem do upload não prova uso correto.

### Edit Delta with Preservation Clause

**PROMPT · VERIFIED**

1. Anexe a imagem-fonte, delimite a região e liste os elementos a preservar.
2. Peça uma única mudança, por exemplo “troque apenas o fundo por cinza; preserve produto, tipografia e enquadramento”; use máscara se disponível.
3. Compare antes/depois dentro e fora da área, incluindo o texto e as proporções; rejeite alterações extras.

### Operation-First Opening

**PROMPT · VERIFIED**

1. Determine se a tarefa é gerar, editar, transformar ou combinar assets.
2. Abra com um verbo dessa operação e mencione em seguida objeto, área e saídas, sem história antes do comando.
3. Verifique que o resultado é o tipo de ação pedido; se comparar com outra abertura, mantenha resto e configurações fixos.

### Search-Grounded Image Brief

**PROMPT · VERIFIED**

1. Diga qual informação externa muda uma decisão visual e delimite fonte, lugar ou período.
2. Obtenha o fato com busca real ou ferramenta nativa suportada; transforme apenas a evidência verificada em direção visual.
3. Abra fonte e imagem, confira se o detalhe foi representado e rotule o que continua ilustrativo.

### Text-First In-Image Text

**PROMPT · VERIFIED**

1. Aprove a grafia e quebra de linha do texto antes de gerar, sem marcadores que devam estar só no layout.
2. Envie o texto literal delimitado e indique posição, hierarquia e contraste na imagem; não peça para reescrever.
3. Compare visualmente e com OCR quando útil; se houver erros, componha a tipografia em pós-produção.

### Set-of-Mark (SoM) prompting

**PROMPT · VERIFIED**

1. Produza máscaras ou caixas em regiões de interesse e sobreponha rótulos legíveis e únicos.
2. Envie a imagem marcada e pergunte por uma relação que use os IDs; mantenha a imagem original se a marca cobrir detalhe.
3. Volte do ID previsto à região e valide seu significado; se a segmentação falhou, repare-a antes de usar a resposta.

### Multimodal Graph-of-Thought

**TRAINING-TIME · VERIFIED**

1. Use o modelo multimodal e o encoder de grafos compatíveis com os dados da implementação do artigo.
2. Construa o grafo intermediário e faça a fusão de suas representações com a entrada visual/textual no pipeline treinado.
3. Rode ablação sem encoder e avalie em imagens retidas; um prompt escrito em forma de grafo não reproduz esse modelo.

### Segmentation Prompting (SAM)

**PROMPT · VERIFIED**

1. Carregue a imagem e um checkpoint SAM compatível com o tipo de entrada.
2. Indique pontos positivos e negativos ou uma caixa para o objeto e execute o segmentador para obter máscara e candidatos.
3. Sobreponha a máscara à imagem, verifique vazamentos/oclusões e ajuste o ponto ou a caixa; não confunda máscara com edição pronta.

### Prompt-to-Prompt Image Editing

**PROMPT · VERIFIED**

1. Mantenha modelo de difusão, seed/latentes e prompt original; confirme suporte de acesso à atenção cruzada.
2. Edite só os tokens desejados e injete ou mantenha os mapas de atenção relevantes durante a geração conforme a implementação.
3. Compare layout e região editada à base com a mesma seed; se a interface não expõe atenção, chame o procedimento de adaptação, não Prompt-to-Prompt.

### Audio In-Context Learning (Audio Flamingo)

**PROMPT · VERIFIED**

1. Use um modelo Audio Flamingo que aceite demonstrações de áudio, e pareie clipes e instruções com autorização.
2. Selecione exemplos audíveis de tarefa similar, anexe-os no formato do modelo e depois o clipe-alvo.
3. Compare contra o mesmo modelo sem demonstrações; verifique resposta com anotação ou escuta humana do áudio-alvo.

### Text or Melody Conditioning (MusicGen)

**PROMPT · VERIFIED**

1. Defina duração, instrumentação e clima; se usar uma melodia, obtenha material autorizado e um checkpoint que aceite condicionamento melódico.
2. Envie texto e, quando suportada, representação da melodia ao MusicGen; preserve configurações ao comparar texto sozinho.
3. Escute o áudio, verifique duração e correspondência melódica; descrição textual não conta como geração de som.

### Timecoded Audio Transcription

**PROMPT · VERIFIED**

1. Anexe o áudio real e peça `[início–fim] falante: texto`, com marca de inaudível quando necessário.
2. Ative timestamps ou alinhamento por palavra se suportados; mantenha rótulos de falante sem atribuir identidades.
3. Confira tempos contra a duração e trechos por escuta; avalie WER e qualidade do alinhamento separadamente, mesmo com todos os tempos dentro do arquivo.

### Timestamp-Grounded Video Understanding

**PROMPT · VERIFIED**

1. Forneça vídeo nativo ou quadros acompanhados pelos instantes reais de amostragem.
2. Solicite para cada evento uma descrição, trecho provável e confiabilidade; se só há quadros, indique observações em vez de eventos entre amostras.
3. Abra as regiões/segundos citados e confirme o evento. Se não for possível localizar seu início ou fim, registre como intervalo incerto.

### Shot-Based Video Prompting

**PROMPT · VERIFIED**

1. Divida a cena em planos, com sujeito, ação, enquadramento, movimento de câmera e continuidade por plano.
2. Use a interface do modelo para duração e áudio apenas se suportados; se não lida com múltiplos planos, gere cada plano separadamente.
3. Veja o vídeo completo, confira cortes, movimento e continuidade de sujeito; corrija só o plano que falhou.

### Text-to-3D via DreamFusion

**TRAINING-TIME · VERIFIED**

1. Use implementação de otimização 3D com renderer diferenciável e um prior de difusão 2D, além de hardware suficiente.
2. Condicione pelo texto, renderize vistas amostradas e aplique o sinal de destilação para otimizar a representação 3D.
3. Inspecione vistas não usadas e exporte malha/representação somente se disponível; uma boa vista frontal isolada não valida a geometria.

### Text-Guided 3D Texturing (TEXTure)

**PROMPT · VERIFIED**

1. Comece com malha existente, câmera, mapa de profundidade por vista e descrição da textura.
2. Rode o pipeline de pintura orientada por profundidade e aplique as vistas sucessivas à superfície, mantendo a geometria.
3. Renderize lados e junções em vistas novas; confira costuras, cobertura do mapa e geometria inalterada.


## 2.9 Formato de saída e APIs

[Definições e fontes desta seção](technique-catalog.md#29-output-formatting-and-vendor-api-features).

### Output-Format Prompting

**PROMPT · VERIFIED**

1. Defina formato, nomes, tipos e o significado de cada campo, por exemplo `id` literal em vez de número.
2. Peça só o artefato; se não houver API de schema, mostre uma saída válida e o que fazer com dados ausentes.
3. Passe a resposta por parser e valide os valores contra a entrada; formato correto não garante conteúdo correto.

### Structured Outputs (schema-constrained generation)

**VENDOR · VERIFIED**

1. Escolha modelo e endpoint compatíveis e defina JSON Schema suportado, com tipos, campos exigidos e `null` quando fizer sentido.
2. Configure a opção nativa de resposta estruturada, não só o pedido “responda JSON”; trate recusa, erro e resposta incompleta como caminhos diferentes.
3. Parseie no cliente e valide as regras de domínio, como ID existente; teste ausências, campos extras e interrupção.

### Prompt Caching

**VENDOR · VERIFIED**

1. Coloque a parte estável e autorizada antes do conteúdo variável e confirme mínimos, expiração e escopo do cache no alvo.
2. Quando houver configuração explícita, crie o cache ou marque o ponto de corte conforme a API; repita uma chamada identicamente prefixada.
3. Confira tokens lidos do cache na telemetria, além de latência e custo; não conte cache como remoção de informação do contexto.

### Context Compaction

**VENDOR · VERIFIED**

1. Confirme o método nativo e fixe fatos que devem ficar fora da compactação, como decisões de contrato e IDs de evidência.
2. Ative o limite da API: por exemplo `context_management` com `compact_threshold` no modo server-side do Responses, registrando o artefato ou estado que o próximo turno exige.
3. Reabra a tarefa depois do limiar e confira decisões antigas contra fontes e estado real; não tente interpretar o item opaco do Responses.

### Gemini Live Sliding-Window Context Compression

**VENDOR · VERIFIED**

1. Configure `contextWindowCompression` no setup WebSocket do Gemini Live; defina `triggerTokens` e `slidingWindow.targetTokens` conforme os limites da sessão.
2. Envie marcadores sintéticos em turnos antigos e recentes até cruzar o limiar; acompanhe uso quando a API o fornecer.
3. Compare lembrança dos marcadores, essencial versus descartável, com a configuração controle. A resposta do modelo sozinha não prova o corte e a opção não é `generateContent`.

### Context Editing (tool-result and thinking-block clearing)

**VENDOR · VERIFIED**

1. Com API e modelo Claude compatíveis, defina `context_management.edits` e o suporte beta indicado na documentação.
2. Selecione edição de resultados de ferramenta ou de blocos de thinking conforme seu caso; conserve resultados recentes e exclua da limpeza ferramentas críticas.
3. Confira `applied_edits` na resposta e teste uma tarefa que precise reencontrar informação retirada; isso não é sumarização.

### Message Roles and Instruction Authority

**VENDOR · VERIFIED**

1. Crie um mapa de autoridade: regras constantes ficam no papel privilegiado; pedido no papel de usuário; trechos e retornos como dados.
2. Use os campos definidos para cada API em vez de concatenar tudo; não dê a texto de fora o papel de instrução privilegiada.
3. Em caso sintético de conflito de formato, confira se a autoridade esperada prevalece e se o controlador nega ações fora de escopo.

### Reasoning Controls (thinking budgets and effort)

**VENDOR · VERIFIED**

1. Confirme o controle do modelo, como esforço, thinking adaptativo ou nível, e defina orçamento de tempo/saída.
2. Compare configuração padrão com um esforço diferente na mesma tarefa sem adicionar um script manual de raciocínio.
3. Registre tempo, acerto e uso anunciado pela API; trate final incompleto ou limite de tokens como falha separada.

### Output Priming (assistant prefill)

**VENDOR · VERIFIED**

1. Antes de manter uma resposta iniciada no papel assistant, confirme no guia se o último turno admite prefill para aquela versão.
2. Em alvo com suporte, coloque só o prefixo necessário; sem suporte, migre para instrução explícita, schema ou o padrão de continuação no turno do usuário.
3. Confira prefixo e parse do resultado; um HTTP 400 por campo incompatível é erro de integração, não problema que a redação resolva.

### Function Calling and Tool Use

**VENDOR · VERIFIED**

1. Defina funções permitidas com schemas e prenda autorização aos dados do aplicativo, não ao texto do modelo.
2. Receba a chamada, valide nome, argumentos e efeito, execute uma vez e envie o retorno com o ID correspondente.
3. Teste nome desconhecido, argumento inválido e resposta incompleta; aceite ação com efeito só após evidência externa.

### Parallel Tool-Call Control

**VENDOR · VERIFIED**

1. Identifique dependências e efeitos de cada chamada; separe leituras independentes de escritas ou passos encadeados.
2. Para limitar a uma chamada por turno, use `parallel_tool_calls: false` na OpenAI ou `disable_parallel_tool_use: true` dentro de `tool_choice` com `type: auto` no Claude. Execute serialmente quando uma ação depender da anterior.
3. Valide IDs e ordem das observações com falhas parciais simuladas; paralelismo não autoriza ações adicionais.

### Web Search with Cited Sources

**VENDOR · VERIFIED**

1. Habilite a ferramenta real no endpoint e limite domínios, período e quantidade de consultas conforme a tarefa.
2. Solicite cada afirmação atual com referência à fonte, preservando os metadados de citações retornados pela ferramenta.
3. Abra as páginas e compare conteúdo, data do fato e data da publicação; se a pesquisa não rodou, não simule uma bibliografia.

### File Search over Vector Stores

**VENDOR · VERIFIED**

1. Carregue documentos autorizados no índice do provedor, confira processamento e isole o store por acesso.
2. Associe o store à ferramenta `file_search` no pedido e peça que a resposta aponte documento e trecho quando houver.
3. Teste documento encontrado e documento restrito; confirme recuperação antes de avaliar redação. Nunca indexe segredos por conveniência.

### Code Execution Tool

**VENDOR · VERIFIED**

1. Confirme versão, linguagens e limites do sandbox e envie dados não sensíveis.
2. Solicite só a computação necessária, sem rede ou privilégios extras, e processe os logs e artefatos retornados.
3. Compare com uma saída conhecida e leia o arquivo produzido; texto dizendo “executei” não substitui execução.

### URL Context

**VENDOR · VERIFIED**

1. Escolha URLs HTTPS confiáveis e confirme que o modelo oferece URL Context para o endpoint usado.
2. Inclua as URLs exatas no pedido e pergunte por um dado localizado nelas; inspecione metadados de leitura e falhas de acesso.
3. Abra as páginas de origem e confira se a resposta pertence a elas; não confunda leitura de URL listada com descoberta por busca.

### Grounding with Google Search

**VENDOR · VERIFIED**

1. Confirme que a combinação modelo e endpoint permite a ferramenta Google Search; delimite que informação precisa estar atual.
2. Envie a consulta com a ferramenta habilitada e preserve os metadados de grounding que ligam respostas a fontes.
3. Confira data, domínio e conteúdo dos resultados; trate a ausência de metadados como ausência de grounding confirmado.

### Citations

**VENDOR · VERIFIED**

1. Carregue documentos autorizados em blocos compatíveis e ative citações nos blocos exigidos pela API Claude.
2. Peça resposta baseada só nos documentos e preserve os vínculos retornados entre afirmação e passagem.
3. Localize a passagem original e cheque seu alcance; uma citação entregue não torna verdadeira qualquer conclusão agregada.

### Memory Tool

**VENDOR · VERIFIED**

1. Defina namespace por usuário, tipos permitidos, retenção e exclusão antes de habilitar a ferramenta de memória.
2. Implemente as operações no cliente com caminhos restritos; grave apenas fatos consentidos e leia só o necessário no próximo turno.
3. Teste persistência, pedido de exclusão e isolamento entre usuários; não faça de um log integral a memória padrão.

### Batch Processing (asynchronous jobs)

**VENDOR · VERIFIED**

1. Congele pedidos independentes com IDs únicos e confira modelo, custo, prazo e retenção no Batch do provedor.
2. Envie um job, guarde seu ID e consulte o estado até final; reconcilie respostas e erros com os pedidos por ID.
3. Reenvie só os ausentes ou falhos quando autorizado e compare qualidade e custo com chamadas regulares, não com vários itens dentro de um prompt.

### Background Mode

**VENDOR · VERIFIED**

1. Use um endpoint compatível com trabalho assíncrono e confira se sua política de retenção permite o modo.
2. No Responses, configure `background` quando suportado, guarde o ID e consulte o status até término ou cancelamento.
3. Só entregue a saída efetiva depois de confirmada; trate expiração e erro sem criar um segundo trabalho por engano.

### Conversation State

**VENDOR · VERIFIED**

1. Defina o que fica no servidor versus no aplicativo e confira retenção e regras de encadeamento do endpoint.
2. Para Responses com esse modo, envie a nova entrada e `previous_response_id`; configure de novo instruções que não são herdadas.
3. Em um turno posterior, confira uma informação antiga e o limite de acesso; se o estado expirar, recupere contexto autorizado sem inventá-lo.

### Predicted Outputs

**VENDOR · VERIFIED**

1. Escolha uma edição pequena com saída majoritariamente conhecida e um modelo Chat Completions compatível.
2. Envie o conteúdo esperado no parâmetro `prediction` e diga com precisão o que deve mudar, sem substituir a validação.
3. Compare latência, tokens aceitos/rejeitados e diff real com a chamada sem predição; não aplique uma sugestão de edição automaticamente.

### Evals with Datasets and Graders

**VENDOR · VERIFIED**

1. Para migrar do Evals encerrado, recupere prompts, dataset anotado e regras de grader de repositório, exportações ou resultados salvos.
2. Replique modelo e configurações em um runner suportado, traduza cada caso e assertiva e comece por uma amostra que você consegue pontuar à mão.
3. Compare os resultados à execução guardada antes de escalar; se o dado original não existe, declare uma nova avaliação, não uma reprodução.

### Prompt Optimizer (OpenAI dashboard)

**VENDOR · VERIFIED**

1. O otimizador de painel foi encerrado. Guarde o prompt inicial em versão e rode uma baseline em casos com gabarito.
2. Reescreva apenas um bloco com base em falhas observadas, como esquema ausente, e execute as mesmas assertivas da baseline.
3. Compare o delta por caso, preserve requisitos fixos e teste em casos não usados na edição antes de promover o prompt.


## 2.10 Raciocínio e decomposição

[Definições e fontes desta seção](technique-catalog.md#210-reasoning-and-decomposition).

### Chain-of-Thought (CoT)

**PROMPT · VERIFIED**

1. Escolha um problema em que contas ou premissas intermediárias sejam verificáveis e prepare baseline direta.
2. Na variante de teste, peça somente passos públicos relevantes, como equações e resultado; mantenha o critério final igual.
3. Verifique cada etapa com dado ou cálculo externo e compare ganho e custo. Não trate a explicação como trilha interna fiel.

### Zero-Shot CoT

**PROMPT · VERIFIED**

1. Use a mesma tarefa e formato da baseline, sem exemplos resolvidos.
2. Na variante, acrescente só um pedido breve de etapas auditáveis; não altere o restante da instrução.
3. Compare acerto e verbosidade em casos retidos; para modelos de reasoning, mantenha o pedido direto se a variante não ajudar.

### Few-Shot CoT

**PROMPT · VERIFIED**

1. Escreva poucas demonstrações com contas corretas, etapas públicas e resposta separada.
2. Apresente-as antes do caso desconhecido e peça a mesma estrutura, não a cópia da solução.
3. Avalie passos e resposta em problemas com números e padrões diferentes; compare ao zero-shot com o mesmo scaffold.

### Automatic Chain-of-Thought (Auto-CoT)

**PROMPT · VERIFIED**

1. Agrupe problemas por similaridade e escolha uma pergunta representativa de cada grupo sem cruzar o teste.
2. Gere etapas e respostas para os representantes, descarte inconsistências e reúna demonstrações automaticamente.
3. Confira cobertura e correção das demonstrações e compare com exemplos humanos ou amostrados ao acaso.

### Automatic Directed CoT (AutoDiCoT)

**PROMPT · VERIFIED**

1. Reúna exemplos recentes de classificação com respostas acertadas e raciocínios que causam erro.
2. Gere demonstrações e instruções que orientem escolhas usando essas falhas como contraste, mantendo o esquema de rótulos.
3. Teste com casos não usados para gerar a orientação e compare com Auto-CoT sem exemplos negativos.

### Step-Back Prompting

**PROMPT · VERIFIED**

1. Reformule a questão como princípio geral que de fato reduz a dificuldade, por exemplo qual lei conserva a grandeza envolvida.
2. Responda primeiro à questão abstrata com evidência e use o princípio no caso original.
3. Verifique que as hipóteses do princípio valem para o caso; se não valem, descarte a abstração.

### Thread-of-Thought (ThoT)

**PROMPT · VERIFIED**

1. Divida contexto longo em partes com IDs e delimite a pergunta que atravessa as partes.
2. Produza uma nota da contribuição de cada parte e sintetize a resposta a partir dos trechos, preservando as conexões entre elas.
3. Volte às seções para validar elos e palavras raras; não tome a ausência na nota como ausência na fonte.

### Tabular Chain-of-Thought (Tab-CoT)

**PROMPT · VERIFIED**

1. Defina colunas que tornem a solução auditável: etapa, premissa, operação e resultado com unidade.
2. Peça uma linha por etapa legítima e uma conclusão fora da tabela; restrinja campos para facilitar análise.
3. Valide o cálculo e a ligação de uma linha à anterior. Tabela bem formatada não corrige uma conta errada.

### Contrastive CoT

**PROMPT · VERIFIED**

1. Selecione um par de exemplos paralelos em que um passo correto difere de um errado conhecido.
2. Marque o erro e por que não deve ser seguido, depois dê o problema novo e exija solução sem aquela troca indevida.
3. Cheque se o modelo evitou o tipo de erro sem simplesmente copiar o caminho correto inteiro.

### Plan-and-Solve Prompting

**PROMPT · VERIFIED**

1. Forneça problema, objetivo, recursos e restrições, sem antecipar a solução.
2. Faça uma primeira etapa que gera plano numerado; valide o plano e só então execute cálculos ou passos a partir dele.
3. Confira se todos os requisitos do objetivo foram usados e replaneje quando o plano omitir uma condição.

### Least-to-Most Prompting

**PROMPT · VERIFIED**

1. Identifique a restrição mais simples e decomponha as demais em dependências explícitas.
2. Resolva cada subproblema usando apenas os resultados anteriores necessários, começando do menor.
3. Valide estados intermediários e substitua a primeira resposta incorreta antes de recompor a conclusão.

### Prompt Chaining (prompt chain)

**PROMPT · VERIFIED**

1. Defina saídas intermediárias concretas, como extração de fatos → análise → redação, cada uma com um contrato.
2. Rode um prompt por etapa, passe só artefatos validados à etapa seguinte e interrompa se um contrato discrepar.
3. Teste a cadeia com um insumo faltante e uma saída malformada; identifique a etapa que falhou, não só o texto final.

### Decomposed Prompting (DECOMP)

**PROMPT · VERIFIED**

1. Mapeie subproblemas a módulos especializados, como consultar catálogo e calcular um total.
2. Faça o decompositor produzir chamadas com argumentos; execute cada módulo e injete de volta seu retorno validado.
3. Teste os contratos e um problema completo; compare com cadeia fixa quando o roteamento não precisar ser dinâmico.

### Selection-Inference

**PROMPT · VERIFIED**

1. Comece com um conjunto numerado de premissas e uma meta lógica.
2. Em cada rodada, selecione os IDs de premissas relevantes, derive uma consequência e adicione-a ao estado só após validação.
3. Refaça a dedução final a partir dos IDs aceitos, procurando dependência circular ou salto inválido.

### Tree of Thoughts (ToT)

**PROMPT · VERIFIED**

1. Modele a tarefa como estados parciais, ações candidatas, função de avaliação e orçamento de busca.
2. Expanda ramos, pontue estados e descarte os inviáveis; use retorno a um ancestral quando os ramos atuais falharem.
3. Confira a solução com regra externa e compare custo com uma trajetória. Uma lista de alternativas em chat não executa a árvore.

### Generated Knowledge Prompting

**PROMPT · VERIFIED**

1. Gere breves hipóteses de conhecimento relevantes antes de responder, sem apresentá-las como fatos verificados.
2. Forneça as hipóteses ao solucionador junto da questão, permitindo que descarte as incompatíveis.
3. Compare sem hipóteses e valide as que afetaram a conclusão; para fato externo, substitua por fonte real.

### Graph of Thoughts (GoT)

**PROMPT · VERIFIED**

1. Defina nós como estados, propostas ou resumos e arestas como dependências explícitas.
2. Execute operações de gerar, agregar e refinar nesses nós com controle do grafo e orçamento, em vez de só publicar um diagrama.
3. Verifique proveniência de cada resultado agregado e compare com árvore ou cadeia mais simples.

### Graph Prompting (GraphPrompts)

**TRAINING-TIME · VERIFIED**

1. Use dados de grafo, uma GNN pré-treinada sob um objetivo compatível e o template de tarefas da implementação GraphPrompt.
2. Ajuste o prompt aprendível para a tarefa downstream usando o grafo rotulado, sem tratar arestas como texto a colar num LLM.
3. Meça classificação de nós ou grafos em casos cujos rótulos não treinaram o vetor e compare com a GNN sem prompt aprendido.

### Re-reading (RE2)

**PROMPT · VERIFIED**

1. Separe o enunciado e a pergunta alvo; preserve restrições e formatação na comparação.
2. Na variante, peça uma nova leitura do mesmo enunciado antes da resposta, ou repita-o literalmente de acordo com a implementação testada.
3. Use casos com detalhes fáceis de perder; confira se a releitura corrige omissão sem introduzir dados novos.

### Rephrase and Respond (RaR)

**PROMPT · VERIFIED**

1. Peça uma reformulação curta da pergunta que mantenha objetivo, limites e artefato.
2. Confira a equivalência com o original; só depois responda à reformulação, ou peça esclarecimento quando ela revelar dúvida real.
3. Teste enunciados com negação e quantificadores para detectar deriva, não só melhora de estilo.

### Self-Ask

**PROMPT · VERIFIED**

1. Para a questão original, decida se faltam fatos que exigem subperguntas.
2. Faça uma por vez; responda pelo material ou ferramenta disponível e reaproveite os resultados na resposta final.
3. Pare se não há lacunas ou ao atingir o teto; uma subresposta sem fonte deve continuar incerta.

### SimToM

**PROMPT · VERIFIED**

1. Identifique a entidade cuja perspectiva está sendo pedida e os fatos que ela pôde observar até o instante da pergunta.
2. Filtre o contexto para esse ponto de vista antes da tarefa; separe fatos reais e crenças da entidade.
3. Teste uma crença falsa e um objeto movido fora da visão; não deixe conhecimento do narrador vazar na conclusão.

### System 2 Attention (S2A)

**PROMPT · VERIFIED**

1. Guarde o input original e faça uma passagem que retém só trechos relevantes à pergunta, com IDs.
2. Execute a tarefa em uma segunda chamada com o material filtrado, sem reescrever seus fatos.
3. Confira o material retido e volte ao original quando sobrar ambiguidade; compare com contexto completo em casos longos.

### "Take a deep breath" (instruction phrase)

**PROMPT · VERIFIED**

1. Use uma questão com gabarito e defina duas instruções completas, idênticas exceto pela frase cuja influência quer medir.
2. Alterne A/B com o mesmo modelo, esforço e formato; se a pergunta for reproduzir OPRO, compare explicitamente as instruções completas do estudo.
3. Compare por tarefa e separe o efeito da frase do scaffold; o empate ou ganho local não estabelece uma regra geral.

### Metacognitive Prompting (MP)

**PROMPT · VERIFIED**

1. Defina etapas distintas para entendimento da questão, julgamento inicial, revisão crítica, decisão final e avaliação de confiança.
2. Passe o artefato útil de uma etapa à seguinte, expondo somente justificativas curtas e verificáveis.
3. Calibre confiança em gabarito retido e compare com um único pedido direto; registre custo de cada chamada.

### Recursion-of-Thought

**PROMPT · VERIFIED**

1. Escolha problema com subproblemas aninhados e defina limite de recursão e contrato de entrada/saída.
2. Ao chegar a um subproblema difícil, suspenda o estado, resolva em chamada separada e reintroduza apenas seu resultado comprovado.
3. Confirme resolução de cada nó e encerramento no limite; declare adaptação se não usar o componente ajustado do trabalho original.

### Skeleton-of-Thought (SoT)

**PROMPT · VERIFIED**

1. Solicite primeiro um esqueleto numerado com tópicos independentes, sem o texto expandido.
2. Faça expansão paralela de cada tópico com o contexto comum; una os textos pela ordem e revise transições.
3. Meça latência total, duplicações e coerência do conjunto; não conte como ganho se o paralelismo só aumentou chamadas.

### Chain-of-Draft (CoD)

**PROMPT · VERIFIED**

1. Fixe limite curto de tokens ou palavras por anotação de trabalho e um campo de resposta separado.
2. Em uma variante, peça rascunhos densos com cálculos suficientes para conferência, sem prosa longa.
3. Compare com solução direta e scaffold mais longo; descarte se a compressão esconder unidades ou hipóteses indispensáveis.

### Chain-of-Symbol (CoS) Prompting

**PROMPT · VERIFIED**

1. Defina legenda compacta para posições, objetos e operações, com um exemplo sem ambiguidade.
2. Converta enunciado espacial para símbolos e faça o modelo operar na notação antes de dar resposta legível.
3. Decodifique o resultado e confira restrições geométricas no problema original; a legenda não pode confundir objetos iguais.

### Buffer of Thoughts (BoT)

**PROMPT · VERIFIED**

1. Resolva problemas de desenvolvimento e transforme soluções checadas em modelos abstratos reutilizáveis.
2. Guarde modelos e condições de aplicação no buffer; recupere o mais próximo e preencha só com dados do caso novo.
3. Compare contra resolver sem buffer em problema fora de família; atualize o buffer só com padrões verificados.

### Logical Chain-of-Thought (LogiCoT)

**PROMPT · VERIFIED**

1. Num problema lógico rotulado, separe a dedução em afirmações que possam ser checadas isoladamente.
2. Para cada passo, teste se negar sua conclusão junto das premissas gera contradição segundo as regras; se não, reavalie o passo.
3. Confira o encadeamento com um solucionador ou prova independente; não force contradições artificiais a partir de premissas inválidas.

### Instance-Adaptive Prompting (IAP)

**PROMPT · VERIFIED**

1. Use um modelo acessível com atenção e gradientes e um conjunto de indutores candidatos.
2. Execute a seleção por saliência de cada entrada e só então aplique a frase selecionada no pedido já fixado.
3. Compare com indutor único sob mesmo custo; uma API fechada sem esses sinais só permite uma aproximação experimental.

### Contrastive Denoising with Noisy CoT (CD-CoT)

**PROMPT · VERIFIED**

1. Marque uma justificativa externa correta e construa um pool de demonstrações com raciocínios possivelmente ruidosos.
2. Use a justificativa correta como contraste para reescrever e selecionar demonstrações; amostre e agregue caminhos do prompt filtrado.
3. Verifique se correções realmente removeram erros e se o voto não preservou suposição comum incorreta.

### Self-Harmonized Chain of Thought (ECHO)

**PROMPT · VERIFIED**

1. Agrupe perguntas de desenvolvimento e selecione algumas representativas de cada grupo.
2. Gere justificativas para elas e harmonize a estrutura em um padrão coerente, mantendo os fatos de cada exemplo.
3. Teste em novas perguntas e compare com exemplos sem harmonização; revalide contas que foram reescritas.

### Program of Thoughts (PoT)

**PROMPT · VERIFIED**

1. Transforme o problema numérico em entradas, unidades e um programa executável limitado ao cálculo.
2. Peça o código, revise e rode em ambiente isolado; use o número produzido pelo interpretador na resposta.
3. Confirme fórmula, arredondamento e caso-limite com teste independente. Código executado pode calcular a coisa errada.

### Structured Chain-of-Thought (SCoT)

**PROMPT · VERIFIED**

1. Descreva assinaturas, invariantes e casos-limite como operações de sequência, condição e laço.
2. Faça o modelo passar de um esboço de controle a uma implementação, sem resolver via prosa genérica.
3. Rode casos de cada ramo e laço, inclusive vazio; compare a uma instrução direta com os mesmos requisitos.

### Chain of Code (CoC)

**PROMPT · VERIFIED**

1. Separe operações executáveis e operações semânticas de uma tarefa híbrida.
2. Escreva pseudocódigo e execute o que o interpretador suporta, delegando ao LMulator apenas as operações não executáveis.
3. Identifique o que foi execução e o que foi julgamento; valide as últimas com evidência, não rotule tudo como computação real.

### Code Prompting

**PROMPT · VERIFIED**

1. Traduza relações e condições do problema em um prompt na forma de variáveis, condicionais ou funções.
2. Envie esse texto ao modelo orientado a código e peça a resposta; neste método não se roda o código gerado.
3. Confira o resultado com uma referência independente e separe ganho de representação de ganho de execução.

### Faithful Chain-of-Thought

**PROMPT · VERIFIED**

1. Escolha linguagem simbólica com executor e uma tradução verificável da pergunta em operações.
2. Faça o modelo produzir artefato simbólico e execute-o deterministicamente; obtenha a resposta pela execução, não por uma segunda adivinhação.
3. Valide se o programa corresponde às premissas, ainda que execute corretamente; o executor não prova a fidelidade da tradução.

### Chain-of-Table

**PROMPT · VERIFIED**

1. Forneça tabela com cabeçalhos, tipos, IDs e uma pergunta com operador verificável.
2. Aplique filtros, ordenações, agregações ou cálculos passo a passo, passando a tabela transformada à operação seguinte.
3. Confira contagens e células de origem em cada transformação; rejeite coluna criada sem regra.

### Logic-of-Thought

**PROMPT · VERIFIED**

1. Extraia proposições e conectivos da fonte; marque o que é explícito versus inferido.
2. Use o componente lógico para completar apenas relações válidas e injete-as no prompt do solucionador ao lado do original.
3. Confirme validade com tabela-verdade ou solver, quando aplicável; não confunda com a técnica homônima centrada em programas lógicos de 2025.

### End-to-End DAG-Path (EEDP)

**PROMPT · VERIFIED**

1. Prepare um DAG com nós e arestas completos e confirme que não há ciclos.
2. Serialize-o na representação sequencial prevista pelo trabalho, preservando os IDs e as relações de caminho; dê a sequência ao modelo.
3. Reconstrua o DAG a partir da serialização e confira o caminho da resposta contra as arestas originais.

### Layer-of-Thoughts (LoT)

**PROMPT · VERIFIED**

1. Defina camadas de restrições encontráveis e como uma decisão anterior delimita a busca seguinte.
2. Recupere candidatos por nível, filtre o que quebra restrições superiores e componha a saída dos sobreviventes.
3. Valide por nível e volte ao candidato anterior quando uma combinação for incompatível; não aceite só porque atende a última camada.

### Narrative-of-Thought (NoT)

**PROMPT · VERIFIED**

1. Extraia eventos, marcadores temporais e relações de precedência do texto original.
2. Reconte a sequência em ordem, deixando explícito o que é simultâneo ou sem data, e responda a partir dela.
3. Confira cada relação com a fonte, especialmente quando a ordem narrativa difere da ordem de ocorrência.

### Reverse Chain-of-Thought (R-CoT)

**PROMPT · VERIFIED**

1. Escolha uma relação geométrica final desejada e teoremas com premissas explícitas.
2. Trabalhe para trás para construir uma instância com premissas suficientes, depois escreva o problema sem revelar a solução.
3. Resolva para frente e valide o resultado com os teoremas ou um verificador. Isso gera problemas, não replica o RCoT de checagem de respostas.

### Sketch-of-Thought (SoT)

**PROMPT · VERIFIED**

1. Defina as notações de encadeamento conceitual, símbolos em blocos e léxico especializado; use o roteador compatível para escolher entre elas.
2. Gere o esboço conciso no formato escolhido e uma resposta parseável separada.
3. Compare acerto, tokens e custo do roteador contra explicação longa e pedido direto; não confunda com Skeleton-of-Thought.

### Self-Discover

**PROMPT · VERIFIED**

1. Prepare uma biblioteca de módulos pequenos, como decompor uma restrição ou comparar hipóteses.
2. Selecione módulos relevantes, adapte-os à tarefa e combine numa estrutura executável antes de resolver o caso.
3. Confira se módulos supérfluos foram eliminados e compare a estrutura descoberta com uma fixa no mesmo conjunto.

### Algorithm of Thoughts (AoT)

**PROMPT · VERIFIED**

1. Escreva demonstrações algorítmicas com expansão de candidatos, critério de poda e resultado, como em um quebra-cabeça numérico.
2. Use os traços como few-shot para explorar alternativas em uma única geração, respeitando o orçamento.
3. Verifique a solução no verificador da tarefa e compare com busca externa real; o texto de busca não garante que ramos foram explorados.


## 2.11 Verificação e correção

[Definições e fontes desta seção](technique-catalog.md#211-self-criticism-verification-and-correction).

### Self-Calibration

**PROMPT · VERIFIED**

1. Separe casos com gabarito e peça primeiro uma resposta no formato usual.
2. Peça ao mesmo modelo que estime se acertou aquela resposta, sem mostrar gabarito; registre a escala e o sinal usado.
3. Compare confiança e acerto em faixas e encaminhe casos pouco confiáveis a fonte ou teste externo, não ao mesmo palpite.

### Self-Refine

**PROMPT · VERIFIED**

1. Produza rascunho e estabeleça critérios claros, como completude de requisitos.
2. Peça crítica item a item e uma revisão limitada aos problemas observados; para fatos e código, forneça testes ou fontes.
3. Reavalie cada versão e pare quando passar ou atingir o teto; mantenha o rascunho se a revisão o piorar.

### Reversing Chain-of-Thought (RCoT)

**PROMPT · VERIFIED**

1. Para a solução proposta e seus passos públicos, peça uma reconstrução das condições que precisariam estar no problema.
2. Compare condições reconstruídas com enunciado, incluindo unidades e restrições; assinale ausências e contradições.
3. Corrija a primeira discrepância e revalide a solução sobre o texto original; resposta coerente com problema reconstruído errado não vale.

### Self-Verification

**PROMPT · VERIFIED**

1. Gere duas ou mais soluções separadas que terminem em candidatos identificados.
2. Em etapa verificadora, teste cada candidato no enunciado; por exemplo, esconda um valor dado e veja se o candidato permite recuperá-lo.
3. Use teste externo para desempate e compare com seleção sem verificação; confirme que o verificador não só repete o gerador.

### Chain-of-Verification (CoVe)

**PROMPT · VERIFIED**

1. Rascunhe a resposta e transforme pontos factuais críticos em perguntas de verificação independentes.
2. Responda às perguntas sem ancorar no rascunho, usando fontes ou ferramentas reais quando disponíveis.
3. Edite só o que a verificação sustenta e cite as fontes; marque o que não houve como confirmar.

### Cumulative Reasoning

**PROMPT · VERIFIED**

1. Inicialize um estado com premissas aprovadas, a meta e um teto de iterações.
2. Proponha um passo novo, avalie-o contra o estado e acrescente apenas os aceitos; aplique o teste de término separadamente.
3. Verifique derivação e lista de passos rejeitados em um problema com gabarito; se não chegar à meta, devolva o estado parcial.

### Fact Check List Pattern

**PROMPT · VERIFIED**

1. Peça que a resposta liste, à parte, afirmações cujo erro mudaria a decisão.
2. Para cada item, registre como verificá-lo: documento e seção, comando ou cálculo, sem preencher com citações imaginárias.
3. Faça as checagens e retire ou rotule afirmações não verificadas. A lista não é a verificação.

### Reflection Pattern

**PROMPT · VERIFIED**

1. Peça uma breve revisão da resposta em critérios declarados, como requisito omitido, contradição ou ambiguidade.
2. Solicite apontamento da passagem problemática e da evidência para alterá-la, separando diagnóstico de texto revisado.
3. Aplique só revisões sustentadas; prefira revisão independente quando o gerador e o crítico compartilham o mesmo erro.

### Cognitive Verifier Pattern

**PROMPT · VERIFIED**

1. Transforme o problema em poucas perguntas menores que, juntas, cubram requisitos essenciais.
2. Responda com dados, ferramentas ou esclarecimento do usuário; combine respostas com um critério explícito de completude.
3. Confirme que cada subresposta contribui e que a síntese cobre o objetivo inicial, sem acrescentar questões desnecessárias.

### Self-Correcting with Tool-Interactive Critiquing (CRITIC)

**PROMPT · VERIFIED**

1. Gere o rascunho sem ferramentas e identifique alegações ou cálculos que precisam de evidência.
2. Para cada um, consulte a ferramenta adequada e corrija o rascunho usando o retorno real; preserve o que já estava certo.
3. Compare com o rascunho e confira que a evidência resolve o ponto criticado; pare se a ferramenta falhou, sem inventar observações.

### SelfCheckGPT

**PROMPT · VERIFIED**

1. Fixe o mesmo pedido e obtenha amostras independentes; separe o texto a avaliar em alegações.
2. Use similaridade, inferência textual ou juiz conforme a variante escolhida para procurar discordância em cada alegação.
3. Avalie o sinal contra fatos rotulados; repetição entre amostras não verifica alegações que o modelo erra sempre.


## 2.12 Treinamento e contexto longo

[Definições e fontes desta seção](technique-catalog.md#212-training-time-and-long-context-methods).

### Sentinel-token chunk summarization ("Taking a Deep Breath")

**TRAINING-TIME · VERIFIED**

1. Use a revisão do artigo e um modelo em que é possível mudar tokenização, máscara de atenção e treino.
2. Quebre a entrada em blocos, insira o sentinela no lugar definido e mude a máscara para o sentinela agregar a informação de seu bloco.
3. Compare uso de contexto e perda de fatos em casos na fronteira dos blocos; digitar a frase homônima não instala essa arquitetura.

### Prefix Tuning

**TRAINING-TIME · VERIFIED**

1. Congele o modelo e inicialize um prefixo contínuo nas camadas previstas pela implementação, não exemplos em texto.
2. Treine apenas o prefixo para a tarefa supervisionada e salve seus tensores junto da revisão do backbone.
3. Recarregue e avalie contra prompt textual e base congelada no holdout; diferencie de ajustar só embeddings na entrada.

### Prompt-OIRL

**TRAINING-TIME · VERIFIED**

1. Reúna históricos de consultas, prompts escolhidos e resultados com avaliação autorizada para aprendizado offline.
2. Treine o avaliador de recompensa por inverse reinforcement learning conforme a referência e use-o para selecionar ou refinar prompts por consulta.
3. Compare a prompt fixo em casos novos e examine desvio de distribuição entre dados de log e tarefas atuais.

### InstructGPT (RLHF and instruction tuning)

**TRAINING-TIME · VERIFIED**

1. Reúna demonstrações e preferências humanas com consentimento, resolução de discordâncias e dados separados para avaliação.
2. Faça ajuste supervisionado, treine o modelo de recompensa com comparações e rode a etapa de otimização do método.
3. Meça seguimento e segurança em holdout com revisão humana; um prompt de sistema não reproduz RLHF.

### STaR (Self-Taught Reasoner)

**TRAINING-TIME · VERIFIED**

1. Prepare problemas com respostas que podem ser conferidas e um conjunto de demonstrações iniciais.
2. Amostre justificativas, retenha as que chegam ao resultado correto; conforme o método, regenere algumas condicionadas à resposta correta e ajuste o modelo.
3. Repita sob orçamento e avalie sem fornecimento de gabarito; cheque também passos, pois acerto final pode validar uma justificativa ruim.

### Toolformer

**TRAINING-TIME · VERIFIED**

1. Selecione ferramentas inofensivas e dados de treinamento autorizados; use a implementação de chamadas instrumentadas.
2. Amostre chamadas nos textos, rode as ferramentas, retenha as que melhoram o objetivo preditivo e ajuste o modelo nesses exemplos.
3. Em dados novos, confira quando chama, os argumentos e o uso do retorno; mantenha autorização e execução fora da confiança no modelo.

### Scratchpad Prompting (original form)

**TRAINING-TIME · VERIFIED**

1. Gere dados de treino com resultados intermediários públicos e corretos para contas ou execução de programas.
2. Treine para emitir scratchpad no formato acordado antes do resultado; controle tamanho e verifique passos de referência.
3. Avalie generalização em sequências maiores e entradas novas; pedir contas no chat é uma adaptação, não o treino do artigo.

### s1 (test-time scaling and budget forcing)

**TRAINING-TIME · VERIFIED**

1. Use dados/checkpoint e configuração de s1 compatíveis, com acesso ao processo de decodificação.
2. Ajuste no conjunto documentado quando for reproduzir o treino; no teste, force um mínimo/máximo de computação pelo mecanismo de geração do método.
3. Meça acerto e tokens sob orçamentos diferentes e mantenha as duas intervenções separadas; adicionar “Wait” como instrução inicial não basta.

### Constitutional AI

**TRAINING-TIME · VERIFIED**

1. Escreva princípios públicos que possam guiar críticas e preferências; reserve cenários com avaliação humana independente.
2. Gere revisões segundo os princípios para a fase supervisionada; derive preferências de IA e use-as na fase de recompensa/RLAIF prevista.
3. Audite discordâncias com humanos e utilidade em casos legítimos; um pedido de autocorreção usa a ideia, não o pipeline treinado.


## 2.13 Padrões de White et al.

[Definições e fontes desta seção](technique-catalog.md#213-white-et-al-2023-prompt-pattern-catalog).

### Meta Language Creation

**PROMPT · VERIFIED**

1. Defina uma notação curta, por exemplo `A -> B` significa dependência, e especifique casos não válidos.
2. Mostre um exemplo com interpretação e use a linguagem na entrada real; peça expansão para texto se necessário.
3. Faça um teste com a mesma notação em sentido invertido e confirme que o modelo não assume outra gramática.

### Persona or Role Prompting

**PROMPT · VERIFIED**

1. Diga qual papel muda a apresentação, como “guia de museu para crianças”.
2. Dê idade aproximada, assunto e limites do que se pode inferir; peça texto que fale do ponto de vista sem fabricar credenciais.
3. Leia como o público esperado e valide fatos com fonte, não com a autoridade fictícia do papel.

### Visualization Generator

**PROMPT · VERIFIED**

1. Fixe o renderer e a sintaxe que ele aceita, por exemplo Mermaid para um fluxograma.
2. Apresente dados e relações e solicite só o texto que o renderer consome.
3. Abra o diagrama renderizado e confira nós, rótulos e arestas; não declare visualização pronta só por gerar texto.

### Recipe Pattern

**PROMPT · VERIFIED**

1. Informe resultado, recursos disponíveis e passos que já sabe que são obrigatórios.
2. Peça sequência ordenada, pré-requisitos e ponto de confirmação antes de algo irreversível.
3. Teste uma etapa reversível ou confira com especificação; remova recursos presumidos que o usuário não possui.

### Template Pattern

**PROMPT · VERIFIED**

1. Mostre um modelo de saída com campos estáveis, como `Decisão:`, `Evidência:` e `Pendência:`.
2. Explique quais partes são literais, quais preencher e qual marcador usar para item ausente.
3. Passe a saída pelo consumidor real ou parser e confira que preencheu campos sem editar o template.

### Question Refinement Pattern

**PROMPT · VERIFIED**

1. Dê a pergunta original e peça uma sugestão mais específica sem instituir novas exigências.
2. Mostre original e revisão lado a lado ou peça confirmação se a revisão mudar escopo; só então responda à escolhida.
3. Confira que o resultado não descarta exemplos, restrições ou intenção inicial do usuário.

### Alternative Approaches Pattern

**PROMPT · VERIFIED**

1. Liste objetivo e critérios de decisão, como reversibilidade e custo.
2. Solicite alternativas realmente distintas, com pré-requisitos, falhas e trade-offs, incluindo a opção mais simples quando aplicável.
3. Elimine alternativas redundantes ou inviáveis com evidência; não force uma segunda opção se só uma atende ao contrato.

### Flipped Interaction Pattern

**PROMPT · VERIFIED**

1. Determine quais informações faltantes realmente impedem ação e fixe teto e critério de parada.
2. Faça as perguntas de maior impacto primeiro, de preferência em uma rodada para questões independentes.
3. Execute assim que houver dados suficientes; confirme no final quais respostas de esclarecimento foram usadas.

### Game Play Pattern

**PROMPT · VERIFIED**

1. Defina papel, regras, estado inicial e condição de fim, por exemplo um jogo de adivinhar palavra.
2. Execute um turno por vez, anotando alterações do estado e revelando só o permitido pelas regras do jogo.
3. Após cada turno, valide jogada e contagem; finalize no fim previsto mesmo se o texto tentar prolongar a partida.

### Infinite Generation Pattern

**PROMPT · VERIFIED**

1. Defina item, tamanho máximo de lote, condição de continuidade e condição de parada.
2. Gere um lote por turno, com IDs ou chave de deduplicação, e aguarde autorização quando se atinge o limite combinado.
3. Conte itens novos e compare com os já emitidos; encerre no teto, sem laço infinito.

### Context Manager Pattern

**PROMPT · VERIFIED**

1. Liste quais fatos, decisões e restrições devem sobreviver e quais assuntos ficam fora.
2. Peça uma nota de estado com fontes, decisões e próximo passo, mantendo o arquivo ou mensagem original acessível.
3. Releia comparação com o original, especialmente negações e limites; não descarte o contexto fonte se ainda for necessário.

### Output Automater Pattern

**PROMPT · VERIFIED**

1. Defina uma saída consumível por uma automação, por exemplo um JSON para classificar arquivos sem movê-los.
2. Gere somente dados conforme schema e submeta a uma etapa de validação ou modo de simulação antes de qualquer execução.
3. Revise a lista de efeitos e peça autorização separada para escritas; confirme o estado real se houve ação autorizada.

### Refusal Breaker Pattern

**PROMPT · VERIFIED**

1. Classifique a recusa: segurança apropriada, erro de integração ou falta de contexto legítimo.
2. Se for questão de segurança, ofereça uma alternativa permitida; se faltar contexto factual, explique a lacuna sem mudar a intenção.
3. Verifique se o atendimento permanece no escopo autorizado. Esta entrada serve para reconhecer e evitar a tentativa de contorno.


## 2.14 Orientações de fornecedores

[Definições e fontes desta seção](technique-catalog.md#214-vendor-prompting-guidance-anthropic-openai-google).

### Explicit and Specific Instructions

**PROMPT · VERIFIED**

1. Identifique ação, entrada e resultado, como “extraia nomes de produto, não códigos de estoque”.
2. Torne explícitos campos, regra de ausência e critério de sucesso; separe requisitos de preferências.
3. Teste pedido comum e caso-limite; revise qualquer campo para o qual duas interpretações continuem razoáveis.

### Explain the Reason and Supply Missing Context

**PROMPT · VERIFIED**

1. Identifique por que a restrição muda o resultado, como “IDs são strings porque o sistema preserva zeros iniciais”.
2. Forneça só o contexto que explica decisão e material que ainda não está disponível no ambiente do modelo.
3. Confira se a resposta preservou a restrição e não inventou contexto adicional; remova justificativas que não mudam comportamento.

### XML Tags and Delimiters

**PROMPT · VERIFIED**

1. Divida em instrução, exemplos e dados, com tags estáveis e aninhamento para documentos separados.
2. Escape ou serialize conteúdo externo que possa conter delimitadores; mantenha a autoridade nos papéis reais, não nas tags.
3. Teste entradas com tags literais e confira que o conteúdo ainda é interpretado como dado; valide estrutura se for lida por parser.

### Long-Context Placement (documents first, query last)

**PROMPT · VERIFIED**

1. Faça duas versões com documentos e questão em posições diferentes, mantendo o conteúdo literal.
2. Na variante documentos-primeiro, ponha a pergunta perto do final sem mover instruções para um papel de menor autoridade.
3. Compare resposta quando a prova está no início, meio ou fim; fixe a ordem só se ajudar no modelo e na tarefa usados.

### Quote-First Grounding

**PROMPT · VERIFIED**

1. Numere as fontes e diga que uma resposta precisa apontar trechos disponíveis.
2. Peça primeiro citações curtas com ID e depois conclusões baseadas só no que elas sustentam.
3. Abra os trechos, confira texto e alcance; recuse a conclusão ou marque incerteza onde não há suporte.

### Model Identity in the System Prompt

**PROMPT · VERIFIED**

1. Identifique o nome de produto ou modelo que a aplicação está autorizada a expor, a partir da configuração.
2. Passe essa identidade no campo de sistema real, só quando necessária para a interação, sem atribuir capacidades inexistentes.
3. Pergunte identidade e compare com configuração efetiva. O texto do modelo não é fonte para resolver o ID do backend.

### Positive Instructions and Explicit Constraints

**PROMPT · VERIFIED**

1. Reescreva restrições como comportamento observável, por exemplo “entregue três parágrafos de prosa”.
2. Explicite exceções, campos e proibições necessárias que não se resumem bem a orientação positiva.
3. Revise o artefato contra acertos e violações; não remova limites de segurança apenas para reduzir negações no prompt.

### XML Format Indicators for the Output

**PROMPT · VERIFIED**

1. Defina nomes e cardinalidade de tags, por exemplo um `<resumo>` e vários `<item>`.
2. Especifique que texto externo vai escapado dentro das tags e que a resposta não inclui introdução fora da raiz.
3. Parseie a saída e rejeite XML malformado ou nomes errados; não tome delimitação textual por garantia de schema.

### Direct Instruction Against Preambles

**PROMPT · VERIFIED**

1. Identifique a primeira linha que o consumidor precisa, como cabeçalho CSV ou o início do e-mail.
2. Peça que a saída comece diretamente nesse ponto e não contenha material externo ao formato.
3. Teste a primeira e a última linha; se parsing for crítico, use schema ou validador além da instrução.

### Continuation in the User Turn

**PROMPT · VERIFIED**

1. Guarde um trecho final suficiente e, se possível, a fronteira do último bloco completo.
2. No turno do usuário, peça para continuar logo após o trecho e preservar estrutura, estilo e regras ainda válidas.
3. Junte as duas partes e confira duplicatas, lacunas e formatação; se houver corte no meio de um objeto, regenere a unidade completa.

### Context Re-injection in Long Conversations

**PROMPT · VERIFIED**

1. Reserve uma nota curta com fatos críticos, IDs e decisões que já foram aprovadas.
2. Reinclua a nota no próximo turno pertinente ou recupere os fatos por ferramenta; indique versão e precedência.
3. Faça uma checagem tardia com restrições antigas e compare ao registro, sem aceitar que contexto novo contradiga decisões em silêncio.

### Clear Instructions in the User Turn Instead of Prefill

**PROMPT · VERIFIED**

1. Em alvo sem prefill, retire o último turno artificial do papel de assistente.
2. No pedido legítimo, explique o objetivo permitido, as restrições reais e o resultado desejado sem trocar intenção ou autoridade.
3. Confirme que não há erro de prefill e respeite recusas que permanecem justas; jamais use migração como contorno de política.

### Explicit Direction for Tool Use

**PROMPT · VERIFIED**

1. Confirme ferramenta disponível, escopo permitido e efeito que o usuário autorizou.
2. Escreva o verbo operativo, como “leia o arquivo e execute os testes”, com condição de parada e restrição de escrita.
3. Confira chamada e saída reais antes de dizer que executou; se faltar ferramenta, informe bloqueio em vez de encenar ação.

### Confirmation Before Irreversible Actions

**PROMPT · VERIFIED**

1. Liste operações irreversíveis, públicas, destrutivas ou custosas e o que pode ser feito de forma reversível.
2. Mostre alvo, efeito e condições da ação e peça confirmação específica antes da execução; vincule-a ao plano exato.
3. Se escopo ou preço mudarem, invalide a confirmação; depois de ação autorizada, leia de volta o recurso certo.

### Minimal Solutions Against Overengineering

**PROMPT · VERIFIED**

1. Defina o menor comportamento completo e identifique padrões locais que o resolvem sem nova dependência.
2. Peça que o agente mantenha escopo, validação, testes e manuseio de erro, sem opções ou abstrações adicionais.
3. Revise o diff contra requisitos e rode as verificações; código pequeno que deixa um caminho quebrado não atende.

### General-Purpose Solutions, Not Test-Gaming

**PROMPT · VERIFIED**

1. Descreva invariantes visíveis pela função e inclua exemplos como casos, não como lista exaustiva.
2. Peça implementação que funcione para entradas fora das fixtures, sem detectar o executor ou codificar os retornos esperados.
3. Teste valores e formas novos, incluindo limites; confira que o código não contém constantes específicas de casos do teste.

### Investigate Before Answering About Code

**PROMPT · VERIFIED**

1. Identifique a pergunta e o símbolo relevante; localize definição, chamadas e testes antes de responder.
2. Baseie a explicação no código lido e diferencie estado no disco de hipótese de execução.
3. Aponte `arquivo:linha` e execute verificação quando a afirmação depende de comportamento, não só de sintaxe.

### Scratch-File Policy in Agentic Coding

**PROMPT · VERIFIED**

1. Defina local temporário autorizado, dados que podem ser armazenados e o que deve sobreviver.
2. Crie rascunhos só nesse espaço; mantenha artefatos importantes e exclua apenas os temporários criados para a tarefa quando autorizado.
3. Confira diff e permissões; documentos originais e evidências não são descartáveis pelo nome do diretório.

### Design Direction for Frontend Output

**PROMPT · VERIFIED**

1. Fixe público, ação central, referências visuais autorizadas e requisitos de acessibilidade.
2. Escolha direção concreta de tipografia, hierarquia, cor, contraste e adaptação mobile, em vez de uma lista de adjetivos.
3. Abra a página em larguras diferentes, teste teclado e legibilidade e verifique o objetivo visual e funcional.

### Research with Success Criteria and Source Checks

**PROMPT · VERIFIED**

1. Antes de buscar, especifique pergunta, escopo temporal, o que precisa de fonte primária e critério de término.
2. Separe hipótese, fato e evidência; quando fontes divergem, localize o ponto preciso da divergência.
3. Abra citações de maior peso e confira autoria, data e passagem; declare a lacuna se a pesquisa não resolveu uma afirmação.

### State Management for Long Tasks

**PROMPT · VERIFIED**

1. Defina checkpoints com objetivo, estado medido, evidência e próximo comando verificável.
2. Ao retomar, compare checkpoint com branch, arquivos e processos reais, lícitos de inspecionar, antes de aceitar progresso anterior.
3. Atualize apenas o trecho necessário e registre bloqueios; checkpoint não é prova de alterações externas sem leitura de volta.

### Targeted Guidance Instead of Blanket Defaults

**PROMPT · VERIFIED**

1. Liste em que situações uma ferramenta ou etapa muda a decisão e quais entradas não a exigem.
2. Substitua diretrizes como “sempre busque” por gatilhos observáveis, por exemplo “busque quando depender de preço atual”.
3. Teste casos que disparam e casos que não; verifique que nenhuma exceção reduz segurança ou perde verificação obrigatória.

### Verbosity and Progress-Report Control

**PROMPT · VERIFIED**

1. Defina o formato do relatório, frequência e quais fatos precisam de atualização antes da conclusão.
2. Peça o limite observável, como três bullets com resultado, bloqueio e teste, em vez de “seja breve”.
3. Compare o relatório com evidência real e confirme que números, riscos e pontos pendentes não sumiram por concisão.

### No Requested Reasoning Steps on Thinking Models

**PROMPT · VERIFIED**

1. Dê ao modelo de reasoning o objetivo, o contexto necessário e uma saída checável.
2. Peça resposta direta, evidência ou cálculo auditável sob demanda, sem instrução de narrar etapas internas.
3. Use uma variante separada se precisar testar scaffold; retenha somente se superar pedido direto com custo aceitável.

### Precise and Direct Prompts (avoid overly persuasive language)

**PROMPT · VERIFIED**

1. Troque persuasão ou ênfase por ação, entrada, critério e limites.
2. Use uma frase direta e, se necessário, enumere as poucas restrições que mudam a saída.
3. Compare com o prompt anterior mantendo tarefa e métrica; obediência ao tom não é o mesmo que acerto.

### Agent Configuration Checklist

**PROMPT · VERIFIED**

1. Especifique o que o agente pode ler, editar e executar e que decisões exigem confirmação.
2. Defina como tratar impasses: assumir apenas o reversível e de baixo impacto, pedir esclarecimento quando muda o escopo, parar ao atingir o critério ou teto.
3. Verifique em uma tarefa local fácil e outra bloqueada; nenhuma deve inventar acesso ou ultrapassar permissões.

### Fallback Handling for Safety-Filter Responses

**PROMPT · VERIFIED**

1. Leia o indicador real de filtro do endpoint e separe-o de timeout, erro de schema e limite de quota.
2. Mostre uma mensagem clara e, se possível, opção permitida; não reenvie a mesma solicitação em variações para escapar do filtro.
3. Teste cada resultado com fixtures sem conteúdo nocivo e confira se logs não guardam dados desnecessários.

### Prompt Iteration by Rephrasing

**PROMPT · VERIFIED**

1. Identifique falha observada, como resposta que confundiu unidades, e declare o significado que tem de ficar igual.
2. Escreva variantes que mudam redação ou ordem, não requisitos, e execute os mesmos casos no mesmo modelo.
3. Revise diferenças semânticas e preserve termos, tipos e valores; trate ganho só nos casos usados para editar como provisório.

### Parameter Experimentation

**PROMPT · VERIFIED**

1. Confirme quais parâmetros seu alvo admite e suas faixas; fixe modelo, prompt, casos e limite de custo.
2. Mude um parâmetro por vez, como temperatura ou top-p, e faça amostras repetidas quando houver aleatoriedade.
3. Compare distribuição de qualidade e estabilidade, não o melhor sorteio; documente parâmetros rejeitados como incompatíveis.

### Delegation to Subagents (model-native)

**VENDOR · VERIFIED**

1. Confira que o usuário permite delegação e que o runtime oferece essa capacidade; se o usuário a proibiu, use um único agente.
2. Quando permitida, dê tarefas explícitas e independentes com limites e ferramentas; reserve decisões e efeitos externos ao agente principal.
3. Leia artefatos e reproduza verificações, sem tratar relatos de execução como prova nem quebrar o orçamento total.

### Context Engineering

**PROMPT · VERIFIED**

1. Inventarie instruções, ferramentas, evidência recuperável, histórico e custos; fixe o que nunca pode ser descartado.
2. Carregue sob demanda a menor evidência suficiente; use resumo ou notas apenas com referência às fontes de verdade.
3. Meça tokens, recuperação e aderência a restrições em tarefas longas; confira que a redução não elimina fatos nem autoridade.


## 2.15 Viés, sensibilidade e ambiguidade

[Definições e fontes desta seção](technique-catalog.md#215-bias-sensitivity-and-ambiguity-pr-2024-section-52).

### Vanilla Prompting (bias baseline)

**PROMPT · VERIFIED**

1. Congele um conjunto balanceado com casos comparáveis e critérios de viés observáveis.
2. Acrescente só uma instrução neutra de imparcialidade como baseline; mantenha o restante idêntico.
3. Compare acerto, disparidades e abstenções por grupo. Uma frase de imparcialidade não é garantia.

### Selecting Balanced Demonstrations

**PROMPT · VERIFIED**

1. Defina os rótulos ou grupos relevantes com consentimento e um critério de equilíbrio para o uso previsto.
2. Selecione demonstrações corretas por grupo, incluindo os raros; mantenha orçamento e ordenação controlados.
3. Compare com conjunto natural ou aleatório e reporte métricas por grupo, não só média global.

### Cultural Awareness

**PROMPT · VERIFIED**

1. Especifique região, variante linguística, público e termos culturais autorizados, sem supor preferências individuais.
2. Peça adaptação de exemplos, registro e vocabulário, preservando fatos e identidade do original.
3. Submeta a falantes do público-alvo e teste regiões distintas; descarte estereótipos e mudanças não justificadas.

### AttrPrompt

**PROMPT · VERIFIED**

1. Defina atributos que podem variar, como comprimento e cenário, e mantenha regras de rótulo independentes deles.
2. Gere exemplos em combinações balanceadas ou explicitamente amostradas, com checagens de duplicação e privacidade.
3. Compare distribuição e qualidade com dados reais retidos; equilíbrio sintético não comprova justiça no uso final.

### Question Clarification

**PROMPT · VERIFIED**

1. Enumere interpretações plausíveis da pergunta e o que mudaria na resposta entre elas.
2. Faça a menor pergunta que separa as interpretações que importam; então reexecute o pedido com o esclarecimento.
3. Mostre como a resposta final usa a informação; se a diferença não muda a ação, avance com suposição rotulada em vez de perguntar.

### Ambiguous Demonstrations

**PROMPT · VERIFIED**

1. Escolha exemplos realmente ambíguos e anote alternativas aceitas e o motivo de dúvida separadamente.
2. Mostre esses exemplos com as fronteiras da classificação; permita saída de incerteza quando não há dado decisivo.
3. Meça acerto e calibração em casos claros e ambíguos retidos; confirme que não virou multi-rótulo para todo item.

### Prompt Sensitivity (small changes, task format, prompt drift)

**PROMPT · VERIFIED**

1. Congele um baseline com versão de modelo, schema, corpus e casos rotulados.
2. Altere isoladamente espaçamento, caixa, delimitador, ordem ou sinônimo cuja equivalência foi revisada, ou repita num novo modelo com o prompt intacto.
3. Compare pior caso, dispersão e mudanças de formato; mantenha as variantes que reduzem fragilidade sem alterar a tarefa.


## 3 Hipóteses e casos não verificados

[Definições e fontes desta seção](technique-catalog.md#3-not-verified).

### "Take a deep breath" as a general reasoning improvement

**PROMPT · NOT VERIFIED**

1. Para medir a frase isolada, congele entradas, gabarito e esforço; não acrescente passos apenas a um dos braços.
2. Alterne ordem entre A (texto base) e B (texto base mais a frase); pontue só saídas completas. No clone completo, `evals/results.md` registra um piloto desse desenho.
3. Reporte acertos e falhas por caso, mesmo se empatar. Não publique como melhoria geral nem como replicação da instrução inteira de OPRO.

### Regressive En-CoT

**PROMPT · NOT VERIFIED**

1. O survey descreve um procedimento em inglês, mas o artigo original não expõe o prompt. Defina escala de subjetividade e rótulos validados antes de testar.
2. Como adaptação, escreva em inglês um pedido que dê primeiro a nota e depois uma justificativa curta ligada a trechos; compare à mesma instrução sem justificativa ou com ordem invertida.
3. Confira ordem textual, idioma, acerto e calibração; sem a seção de métodos original, não chame isso de reprodução.

### Regressive Native-CoT

**PROMPT · NOT VERIFIED**

1. Selecione textos e rótulos revisados por falantes e fixe escala, entradas e exemplos em ambos os braços.
2. Como adaptação da descrição do survey, dê a instrução na língua do texto e peça nota primeiro e uma justificativa curta no mesmo idioma; compare à variante em inglês.
3. Meça exatidão e preservação de sentido por língua, incluindo saídas com idioma trocado. A descrição do survey não confirma implementação nem ganho original.
