# Pesquisa de engenharia de prompts — auditoria e alterações

Base: `829b67848a834b439eb53073cddaf3c6c9010c2b`. Coleta em 14/12/2026 (UTC−03); consolidação registrada em 2026-12-15T02:36:07Z.

## Resultado

Foram auditados **223 rótulos ou entradas** dos recortes abaixo, não 223 técnicas distintas. O [catálogo](../references/technique-catalog.md) passou de 313 para **328 registros**. A primeira rodada fez 16 adições, oito promoções por evidência e retirou uma lacuna genérica coberta por Selective Context. A segunda substituiu a lacuna sobre compaction da Google pelo mecanismo específico do Gemini Live: são **326 `VERIFIED` e dois pendentes**.[51][52] `VERIFIED` quer dizer fonte identificada e mecanismo conferido para as entradas revisadas, não eficácia universal, execução da implementação ou aptidão para uso automático. `NEW` segue a convenção dos baselines do catálogo, não a data de descoberta nem novidade acadêmica.

A revisão cruzou pesquisa do subagente `gpt-6-luna` com esforço `max` e abertura direta dos originais. Não houve agentes adicionais. O parecer Luna ajudou a localizar o ESPO correto, mas omissões no parecer não foram tratadas como prova de ausência. No primeiro A/B em esforço `low`, o placar foi 4/6 para cada variante. A ablação posterior da regra de preservação de esquema deu 7/8 para cada variante em casos novos; esclarecer o significado de um campo resolveu o único desacordo com o gabarito nos dois prompts. Veja a distinção entre comparação e diagnóstico em [resultados e dados](results.md).

## O que foi varrido integralmente dentro do recorte

A [matriz de cobertura](survey-coverage.tsv) dá fonte, localizador, rótulo, decisão e nome canônico. PDF conferido nos diagramas do *Prompt Report* v6; HTML para ler o texto e ancorar as seções.[1][2] O HTML de algumas figuras mostra só `{forest}`, por isso a extração foi feita no PDF. Inclui ramos intermediários das figuras. Fig. 2.3 e áudio têm suporte também nas seções em prosa. O resumo do survey fala em 58 técnicas de prompting para LLMs e 40 de outras modalidades; não equiparamos números do abstract à contagem de rótulos ou à união de todas as figuras.[1]

A segunda revisão percorreu os subtítulos de técnica da §2 de Sahoo v2 e todas as linhas da Tabela I de White et al.[3][4] A classificação de ferramentas APO foi conciliada com a Tabela 3 de Cui et al.; plataformas e bibliotecas não viraram métodos duplicados.[31]

| Recorte do corpus | Itens |
|---|---:|
| Prompt Report v6 • fig. 2.2 | 61 |
| Prompt Report v6 • fig. 2.3 | 6 |
| Prompt Report v6 • fig. 3.1 | 25 |
| Prompt Report v6 • fig. 3.2 | 14 |
| Prompt Report v6 • prosa | 1 |
| Prompt Report v6 • fig. 4.1 | 18 |
| Prompt Report v6 • fig. 4.2 | 17 |
| Prompt Report v6 • fig. 5.2 | 16 |
| Sahoo v2 • §2 | 41 |
| White et al. • tabela I | 16 |
| Cui et al. • tabela 3 | 8 |

Decisões: 158 cobertos pelo catálogo prévio, 33 agrupados sob entradas existentes com nota de escopo, 7 incorporados ou promovidos, 23 categorias/recursos não contados como técnica, 2 apenas conceituais. Um rótulo pode apontar para mais de uma entrada. O papel de um acrônimo foi conferido no contexto: DSP na fig. 4.1 é Demonstrate-Search-Predict; DSP em outras fontes pode ser Directional Stimulus Prompting. R-CoT em Sahoo é geração de problemas; o ReverseCoT em Schulhoff é verificação por reconstrução.[1][3]

Além do cruzamento semântico, os **220 IDs arXiv** presentes como links no catálogo tiveram [metadados de título, revisão e autor conferidos](arxiv-metadata.tsv). Usei a API Atom em lotes e a página original para o 220º ID (PhaseEvo/SEE). Para reproduzir, extraia os IDs dos links arXiv e passe os únicos em `id_list` à API.[49] Resolver ID e título não confirma a explicação inteira, os números citados ou a implementação de cada entrada.

## O que mudou e por quê

| Área | Decisão aplicada | Limite |
|---|---|---|
| Instrução, ICL e formato | Começar com objetivo, critérios observáveis e formato explícito; exemplos quando esclarecem algo. Comparar com versão direta e preservar tipo de cada campo. Evidência: recomendações de fornecedores e estudo de many-shot.[5][6][20] | Exemplos e delimitadores não garantem o formato ou o valor. Validar JSON/código fora do modelo. |
| CoT e verificação | Removi a regra universal de degradação. OpenAI recomenda prompt direto em modelos de reasoning; Sprague reporta ganhos concentrados em tarefas matemáticas/lógicas e Liu encontra efeitos mistos e quedas em algumas tarefas.[5][8][9] Reflexão sem feedback pode reforçar erro; prefira fonte, regra ou teste executável.[10] | Não medir desempenho do modelo pelo linter ou pedir raciocínio interno; os estudos não são um teste do Luna. |
| Amostragem e decomposição | AutoDiCoT entrou como método do estudo de caso; Uncertainty-Routed CoT foi confirmado no relatório Gemini §10.2; Selection-Inference foi localizada no original.[1][39][40] | São procedimentos distintos, alguns com várias chamadas ou limiar calibrado. PanelGPT é simulação em uma resposta, não debate independente.[45] |
| Contexto, recuperação e agentes | Posicionamento da informação é variável testável. Mantive RAG, mecanismo de cache e compressão como coisas distintas. Selective Context entrou como pré-processamento com perdas. Handoff: objetivo, estado confirmado, evidência, ação limitada e bloqueio.[13][14][16] | Não comprimir sem testar retenção. Salvar estado no harness não é trocar o texto do prompt; posição recomendada é por modelo/caso.[7] |
| Otimização | SEPO registra quais casos cada edição estrutural corrigiu ou quebrou; ESPO agrupa erros e usa seleção por estabilidade. GEPA continua baseline distinto.[15][41][17] PhaseEvo v1 e SEE v2 são revisões do mesmo ID; PromptPrism separa estrutura funcional, semântica e sintaxe.[47][42][19] | Não adicionar infraestrutura de otimização sem dados rotulados, holdout, medida de custo e comparação. As avaliações publicadas são específicas.[21][22] |
| Avaliação | Promptception é um framework de sensibilidade multimodal, não classificador multilíngue. Sclar reporta sensibilidade ao formato; Hua mostra que notas rígidas podem confundir diferença de redação com erro semântico.[18][11][12] MEEP e HD foram separados como rubrica e variante baseline.[43] | Quando o formato é um contrato, violá-lo é erro real; para texto aberto, separar equivalência semântica e preferência de uma checagem sintática. |
| Multilíngue | Fontes originais reabertas para Wu/Hu e TALENT; preservação de termos e consistência entre turnos entram no critério de aceitação.[44][48] | Não extrapolar os resultados para outros idiomas ou domínios. O survey multilíngue foi usado para localizar obras, não para promover todas as suas entradas.[46] |
| Imagem e segmentação | Mantive brief/renderer e acrescentei a diferença entre mascarar com SAM, usar as marcas na pergunta e editar por cross-attention com Prompt-to-Prompt.[23][25] | São operações diferentes e não são suportadas por qualquer endpoint por escrever o nome no prompt. |
| Áudio, vídeo e 3D | Áudio: exemplos de ICL, condicionamento musical e transcrição com timecode.[33][26][37] Vídeo: grounding temporal e direção de tomada.[27][35][36] 3D: DreamFusion otimiza uma cena; TEXTure edita uma malha existente. O GoT multimodal verificado usa um encoder de grafo.[24][34][38] | Não confundir análise e geração. As novas coberturas são orientações e referências; não foram adicionados provedores de áudio, vídeo ou 3D ao Studio. |
| Defensiva e ferramentas | Uso de read-only quando basta, conteúdo externo como dado, aprovação antes de efeitos externos, recuperação baseada em evidências e limite de tentativas. A lista de White foi mantida como história, sem transformar nomes de risco em instruções de uso.[1][4][14] | Mecanismos de API, harness, treinamento e glossário não são tratados como sinônimos de prompt textual. |

## Correções do relatório preliminar

| Referência anterior | Checagem direta | Decisão |
|---|---|---|
| `2026.acl-long.375` como SEPO | RSDA, outro título.[28] | Substituído por `2026.findings-emnlp.1895`.[15] |
| `2026.acl-long.647` como ESPO | DPWriter, outro título.[29] | Substituído por `2026.findings-emnlp.876`, com mecanismo corrigido.[41] |
| `2606.06994` como Promptception | *Principles of Concept Representation in Sentence Encoders*.[30] | Usa `2025.findings-emnlp.1302` e descreve análise de sensibilidade multimodal.[18] |
| `2410.21333` como Sprague | *Mind Your Step (by Step)*, de Liu et al.[9] | Mantido como estudo distinto; Sprague está em `2409.12183`.[8] |
| `2509.01790` como verificação de fatos em vídeo | *Flaw or Artifact?*, de Hua et al., sobre medida de sensibilidade.[12] | Vídeo usa Video SimpleQA como benchmark distinto.[27] |
| Página Amazon sobre Speech Primitives | URL devolveu HTTP 404 e o título exato não foi confirmado por busca. | Não catalogado. Audio Flamingo e MusicGen são alternativas com fonte lida.[33][26] |
| ID OpenReview `RQm2K9nUjX` como GEPA | Reabertura pediu desafio de navegador; não confirmei esse ID. | Usa o título e o ID verificados no arXiv `2507.19457`.[17] |

## Controles e lacunas

- **Complemento do playbook:** Ambiguity Context entrou como a baseline PaLM-with-context de Pilault et al. (contexto conhecido antes da tradução, sem a conversa de esclarecimento). O survey também distingue Regressive Native-CoT de Regressive En-CoT; apenas o survey descreve a variante nativa, por isso ambas continuam não verificadas no original. O recorte do levantamento acima é histórico.[46][50][65]
- **Rerank:** o artigo de MAPS usa a mesma instrução da baseline direta, amostra três traduções extras e escolhe por estimativa de qualidade; não fornece ao gerador os aspectos que distinguem MAPS. A entrada descreve esse pipeline, não um reranker genérico de documentos.[68]
- **Iterative Prompting:** o §2.30 do survey descreve rotulagem que carrega o rótulo anterior; não é revisão de tradução. Nie et al. comparam essa baseline a uma chamada independente por token. Yang et al. revisam traduções em duas etapas com exemplos recuperados como feedback; não usaram revisão humana em cada chamada experimental.[46][72][73]
- **Treino:** AES aprende a escolher o que anotar; UDR treina um recuperador de demonstrações; GraphPrompt ajusta um vetor para uma GNN congelada. Os três exigem um componente treinado, embora o modelo-alvo possa ficar congelado.[69][70][71]
- **Recursos arquivados:** a OpenAI registra o desligamento da API e do painel de Evals e do Prompt Optimizer em 30 de novembro de 2026. O playbook mantém as entradas históricas, mas dá passos de migração, sem instruir a usar os serviços encerrados.[66][67]
- Descoberta da skill verificada com Codex CLI 0.177.4 em HOME temporária. O YAML tem `name` e `description`; a CLI encontrou a skill e os links em um clone completo. A cópia sem Git trouxe 11 referências Markdown, sem depender do renderer/Studio. A especificação de Agent Skills documenta os campos, não garante ativação em outra CLI.[32]
- `check_repo` cobre a idade de ambos os catálogos, e o Studio nomeia cada fonte vencida sem bloquear o plano. Isso **não** equivale a confirmar IDs, preços ou funcionamento ao vivo dos provedores.
- **Gemini Live:** `contextWindowCompression` pertence à configuração WebSocket; `slidingWindow` descarta contexto mais antigo, preservando instruções de sistema e turnos de prefixo segundo a referência. Não é um resumo server-side nem cache.[51][52]
  Não confirmei controle equivalente para `generateContent` ou Interactions v1.[53][54]
- **Teste do Live:** não executado. A tabela oficial lista entrada e saída do Gemini 4 Live no Free Tier, mas a API requer credencial e não havia chave Gemini disponível no ambiente.[57][60]
- **Roteamento de texto:** removi a indicação de Argon como alvo atual no guia. O Google documenta redirecionamento de `gemini-4-argon` para `gemini-4-carbon` a partir de 15 de dezembro de 2026. Essa mudança não foi testada com uma chamada.[59]
- **"Take a deep breath":** o resultado do OPRO mede uma instrução inteira que também pede passos, em um cenário do GSM8K; a comparação não isola o efeito da frase inicial. O estudo de Battle e Gollapudi também encontrou resultados diferentes por modelo.[55][56] No [piloto que isolou a frase](results.md), `gpt-6-luna` (`low`) ficou em 3/8 com ou sem ela, nos mesmos casos. A alegação geral continua `NOT VERIFIED`.
- **Regressive En-CoT:** o nome foi criado pelo survey de Vatsal et al., que descreve dar a nota de subjetividade antes de justificá-la.[46] O resumo original confirma análise de subjetividade em nove línguas com GPT-4 e BARD. A página do primeiro autor corrobora a identificação do estudo, mas tampouco mostra a ordem exata das instruções. O método completo segue `NOT VERIFIED`.[50][58]
  Os links de texto integral informados pelo Crossref também retornaram a prévia de assinatura; a URL de PDF respondeu HTTP 200, mas serviu HTML. Sem a seção de métodos, não promovi a entrada.[63][64]
- **Áudio local:** o [piloto](results.md) usou a conversão Whisper base da Systran e apenas o parâmetro `initial_prompt` para testar um glossário. Não é uma validação do Gemini Live nem de um contrato de outro provedor.[61][62]
- Não fiz triagem dos milhares de trabalhos da revisão de Schulhoff, nem repliquei algoritmos, preços ou geração de imagens, som ou 3D em provedores externos. Nenhum corpus fechado autoriza afirmar "todas as técnicas existentes".

## Sources

[1] https://arxiv.org/html/2406.06608v6 — Schulhoff et al., The Prompt Report v6 — §§2–5, diagrams in the PDF
[2] https://arxiv.org/pdf/2406.06608v6 — The Prompt Report v6 PDF — Figures 2.2, 3.1–3.2 and 4.1–4.2
[3] https://arxiv.org/html/2402.07927v2 — Sahoo et al., v2 — headings in section 2
[4] https://arxiv.org/html/2302.11382 — White et al., Table I — 16 prompt patterns
[5] https://developers.openai.com/api/docs/guides/reasoning-best-practices — Reasoning best practices | OpenAI API
[6] https://developers.openai.com/api/docs/guides/prompt-engineering — Prompt engineering | OpenAI API
[7] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices — Prompting best practices
[8] https://arxiv.org/abs/2409.12183 — To CoT or not to CoT? Chain-of-thought helps mainly on math and symbolic reasoning
[9] https://arxiv.org/abs/2410.21333 — Mind Your Step (by Step): Chain-of-Thought can Reduce Performance on Tasks where Thinking Makes Humans Worse
[10] https://arxiv.org/abs/2310.01798 — Large Language Models Cannot Self-Correct Reasoning Yet
[11] https://arxiv.org/abs/2310.11324 — Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I learned to start worrying about prompt formatting
[12] https://arxiv.org/abs/2509.01790 — Flaw or Artifact? Rethinking Prompt Sensitivity in Evaluating LLMs
[13] https://arxiv.org/abs/2307.03172 — Lost in the Middle: How Language Models Use Long Contexts
[14] https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents — Effective harnesses for long-running agents
[15] https://aclanthology.org/2026.findings-emnlp.1895 — SEPO: Evidence-Grounded Prompt Optimization via Structural Editing
[16] https://arxiv.org/abs/2310.06201 — Compressing Context to Enhance Inference Efficiency of Large Language Models
[17] https://arxiv.org/abs/2507.19457 — GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning
[18] https://aclanthology.org/2025.findings-emnlp.1302 — Promptception: How Sensitive Are Large Multimodal Models to Prompts?
[19] https://aclanthology.org/2026.findings-eacl.61 — PromptPrism: A Linguistically-Inspired Taxonomy for Prompts
[20] https://arxiv.org/abs/2603.05829 — Test-Time Adaptation via Many-Shot Prompting: Benefits, Limits, and Pitfalls
[21] https://arxiv.org/html/2605.26655 — Why Prompt Optimization Works, and Why It Sometimes Doesn’t — A Causal-Inspired Edit-Level Analysis
[22] https://arxiv.org/abs/2610.24913 — A Cross-Domain Evaluation of Prompting Techniques for Large Language Models
[23] https://arxiv.org/abs/2304.02643 — Segment Anything
[24] https://arxiv.org/abs/2209.14988 — DreamFusion: Text-to-3D using 2D Diffusion
[25] https://arxiv.org/abs/2208.01626 — Prompt-to-Prompt Image Editing with Cross Attention Control
[26] https://arxiv.org/abs/2306.05284 — Simple and Controllable Music Generation
[27] https://arxiv.org/abs/2503.18923 — Video SimpleQA: Towards Factuality Evaluation in Large Video Language Models
[28] https://aclanthology.org/2026.acl-long.375 — RSDA: Restoring Stale Data Affinity via Dynamic Renovation Strategy for Mitigating Data Scarcity
[29] https://aclanthology.org/2026.acl-long.647 — DPWriter: Reinforcement Learning with Diverse Planning Branching for Creative Writing
[30] https://arxiv.org/abs/2606.06994 — Principles of Concept Representation in Sentence Encoders
[31] https://aclanthology.org/2025.findings-acl.1140 — Heuristic-based Search Algorithm in Automatic Instruction-focused Prompt Optimization: A Survey
[32] https://agentskills.io/specification — Specification - Agent Skills
[33] https://arxiv.org/abs/2402.01831 — Audio Flamingo: A Novel Audio Language Model with Few-Shot Learning and Dialogue Abilities
[34] https://arxiv.org/abs/2302.01721 — TEXTure: Text-Guided Texturing of 3D Shapes
[35] https://cloud.google.com/vertex-ai/generative-ai/docs/video/video-gen-prompt-guide — Video generation prompt guide | Gemini platform | Google Cloud Documentation
[36] https://cloud.google.com/vertex-ai/generative-ai/docs/multimodal/video-understanding — Video understanding | Gemini platform | Google Cloud Documentation
[37] https://cloud.google.com/vertex-ai/generative-ai/docs/multimodal/audio-understanding — Audio understanding (speech only) | Gemini platform | Google Cloud Documentation
[38] https://arxiv.org/abs/2305.16582 — Beyond Chain-of-Thought, Effective Graph-of-Thought Reasoning in Language Models
[39] https://arxiv.org/html/2312.11805 — Gemini: A Family of Highly Capable Multimodal Models
[40] https://arxiv.org/abs/2205.09712 — Selection-Inference: Exploiting Large Language Models for Interpretable Logical Reasoning
[41] https://aclanthology.org/2026.findings-emnlp.876 — ESPO: Error-Structured Prompt Optimization via Diagnose, Diversify, and Stabilize
[42] https://arxiv.org/abs/2402.11347 — SEE: Strategic Exploration and Exploitation for Cohesive In-Context Prompt Optimization
[43] https://aclanthology.org/2023.findings-emnlp.137 — MEEP: Is this Engaging? Prompting Large Language Models for Dialogue Evaluation in Multilingual Settings
[44] https://aclanthology.org/2024.lrec-main.1362 — Teaching Large Language Models to Translate on Low-resource Languages with Textbook Prompting
[45] https://github.com/holarissun/PanelGPT — GitHub - holarissun/PanelGPT: We introduce new zero-shot prompting magic words that improves the reasoning ability of language models: panel discussion!
[46] https://arxiv.org/html/2505.11665v1 — Multilingual Prompt Engineering in Large Language Models: A Survey Across NLP Tasks
[47] https://arxiv.org/abs/2402.11347v1 — PhaseEvo: Towards Unified In-Context Prompt Optimization for Large Language Models
[48] https://aclanthology.org/2023.wmt-1.15 — Exploring Prompt Engineering with GPT Language Models for Document-Level Machine Translation: Insights and Findings
[49] https://info.arxiv.org/help/api/user-manual.html — arXiv API User's Manual
[50] https://link.springer.com/article/10.1007/s42979-024-02770-z — Navigating Linguistic Diversity: In-Context Learning and Prompt Engineering for Subjectivity Analysis in Low-Resource Languages (publisher abstract)
[51] https://aistudio.google.com/api-reference/live — Live API - WebSockets API reference
[52] https://aistudio.google.com/docs/live-api/session-management — Session management with Live API
[53] https://aistudio.google.com/api-reference/generate-content/generate-content — Generating content (generateContent request)
[54] https://aistudio.google.com/api-reference/interactions-api?api-version=v1 — Gemini Interactions API v1
[55] https://arxiv.org/html/2309.03409 — Large Language Models as Optimizers
[56] https://arxiv.org/html/2402.10949v2 — The Unreasonable Effectiveness of Eccentric Automatic Prompts
[57] https://aistudio.google.com/docs/pricing — Gemini Developer API pricing — Gemini 4 Live, Free Tier
[58] https://www.satyamdwivedi.com — Satyam Dwivedi — selected work, project summary
[59] https://aistudio.google.com/docs/deprecations — Gemini deprecations — Gemini 4 models
[60] https://aistudio.google.com/docs/api-key — Using Gemini API keys — request authentication
[61] https://huggingface.co/Systran/faster-whisper-base — Systran/faster-whisper-base — author-maintained model card
[62] https://github.com/SYSTRAN/faster-whisper/blob/v1.2.1/faster_whisper/transcribe.py — faster-whisper v1.2.1 — WhisperModel.transcribe implementation
[63] https://api.crossref.org/works/10.1007/s42979-024-02770-z — Crossref metadata — Navigating Linguistic Diversity, publisher fulltext links
[64] https://link.springer.com/article/10.1007/s42979-024-02770-z/fulltext.html — Springer publisher fulltext URL — subscription preview only
[65] https://arxiv.org/pdf/2301.10309 — Pilault et al., Interactive-Chain-Prompting — PaLM-with-context baseline (§5 and Appendix B)
[66] https://developers.openai.com/api/docs/guides/evals — OpenAI — Migrate from OpenAI Evals
[67] https://developers.openai.com/api/docs/guides/prompt-optimizer — OpenAI — Improve prompts with evaluations
[68] https://arxiv.org/html/2305.04118v3 — He et al. — MAPS preprint v3, §3.1 Rerank baseline
[69] https://arxiv.org/html/2211.04486 — Zhang et al. — Active Example Selection for In-Context Learning, §3
[70] https://arxiv.org/html/2305.04320 — Li et al. — Unified Demonstration Retriever for In-Context Learning, §2
[71] https://arxiv.org/html/2302.08043 — Liu et al. — GraphPrompt, learnable prompts and frozen GNN
[72] https://arxiv.org/html/2402.18397v2 — Nie et al. — Decomposed Prompting; §3 and Appendix A.2 Iterative Prompting
[73] https://arxiv.org/html/2310.08908 — Yang et al. — Human-in-the-loop Machine Translation; §2
