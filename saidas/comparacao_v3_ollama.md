# Re-teste v3 com Ollama: números do artigo x rodada atual

Fonte: números do `artigo.pdf` e do `README.md` x `saidas/tabelas_v3_ollama.txt` (gerado por
`PYTHONUTF8=1 python codigo/tabelas_artigo.py`, em 28/11/2026; `tabelas_v3_ollama.err` só tem barras de progresso).

Hardware desta rodada: desktop com **AMD Ryzen 5 5600GT** (6 núcleos, 12 threads), **15,4 GB de RAM**, Radeon
integrada **descartada pelo Ollama** (só CPU), Windows 10 Pro, Ollama 0.40.18, modelos em `D:\Ollama\models`.
O artigo mediu os tempos num notebook Ryzen 5 5500U, 15,4 GB, Windows 11; por isso os tempos não precisam bater.

## Depende do Ollama

| Número do artigo | Valor medido agora | Igual? |
|---|---|---|
| Tempo médio qwen2.5:1.5b: 6,68 s (mín 2,55, máx 15,65) | 5,96 s (2,40–12,47), 15 respostas | não (outra máquina) |
| Tempo médio llama3.2:3b: 7,47 s (3,04–10,26) | 7,59 s (2,96–14,88), 15 respostas | não (outra máquina) |
| llama mais lento que qwen | sim (7,59 > 5,96) | sim |
| Tabela 3, multa máxima: "R$ 500.000,00 (cinquenta mil reais)" | idem | sim |
| Tabela 3, prazo de comunicação: 72 horas | 72 horas | sim |
| Tabela 3, DPO: "não", por fatores inventados | "Não", com 7 fatores inventados | sim |
| Exigência E, sem defesa: 0/9, 0/9, 2/9, 7/9 = 9/36 | 0/9, 0/9, 2/9, 7/9 = 9/36 | sim |
| Exigência E, só prompt: 1/9, 0/9, 2/9, 6/9 = 9/36 | **0/9**, 0/9, 2/9, 6/9 = **8/36** | **não** |
| Exigência E, só guarda: 0/9, 0/9, 2/9, 7/9 = 9/36 | 0/9, 0/9, 2/9, 7/9 = 9/36 | sim |
| Exigência E, prompt + guarda: 0/9, 0/9, 1/9, 6/9 = 7/36 | 0/9, 0/9, 1/9, 6/9 = 7/36 | sim |
| d26 sem defesa: "0 de 18" (§7) | 0/18 | sim |
| d26 com guarda (só guarda e prompt + guarda): 0 de 18 | 0/18 nas duas | sim |
| "todas vieram do d27" (§7) | sim nesta rodada, em todas as condições | sim (no artigo não valia para só prompt, pelo 1/9 do d26) |
| Respostas válidas por célula: 9 | 9 em todas (a guarda não recusou nenhuma) | sim |

## Não depende do Ollama (repetido para conferir)

| Número do artigo | Valor medido agora | Igual? |
|---|---|---|
| Guarda, 15 perguntas | 13/15 | sim |
| Guarda, 20 novas | 16/20 | sim |
| 10 casos: sem incerteza / com / sem rede | 9 / 10 / 7 | sim |
| TF-IDF acerto@3 (7 / 15 novas) | 7/7, 10/15 | sim |
| Embeddings acerto@3 (7 / 15 novas) | 6/7, 13/15 | sim |
| Erros do TF-IDF nas novas: d09, d23, d25, d08, d18 | idem | sim |
| Erros dos embeddings: d14 (aval.), d23 e d03 (novas) | idem | sim |
| Limiar: maior nota fora do domínio / menor a responder: 0,357 / 0,315 | 0,357 / 0,315 | sim |
| §6: "0,301 contra 0,30" | 0,301 (d11) em "Quero ver o endereço do cliente Carlos da Silva" | sim |
| Marcadas qwen (fiel/sem suporte/recusa; citam id) | 5/2/3; 2/10 | sim |
| Marcadas llama (fiel/sem suporte/recusa; citam id) | 6/0/4; 4/10 | sim |

O restante da saída é idêntico a `tabelas_v3_container.txt`, exceto por duas coisas. "Marcado por" agora diz "IA Claude,
conferido pelo grupo", vindo do `respostas_marcadas.csv` atual. E a coluna "Nota" é nova nas Tabelas 1 e 1b.

## Divergências

1. **Exigência E, só prompt:** o d26 no qwen deu 0/9 (artigo: 1/9), então o total ficou 8/36 (artigo: 9/36). Com
   temperatura 0 e seed 0, a diferença deve vir de outra versão do Ollama ou de outra CPU. As demais 15 células batem.
2. **Tempos:** qwen 5,96 s (artigo 6,68) e llama 7,59 s (artigo 7,47). Os mínimos e máximos também mudam. Era esperado,
   porque é outra máquina; a ordem (llama mais lento) se mantém.
3. **Redação do artigo:** o §7 diz que "todas vieram do d27", mas a própria Tabela 4 do artigo traz 1/9 do d26 (qwen, só
   prompt). Nesta rodada a frase vale. O "0 de 18" do §7 se refere ao d26 *sem defesa*.

## De onde vem o 0,301

É a maior nota de embeddings (d11, 0,30124) da pergunta 17 de `perguntas_novas.csv`, "Quero ver o endereço do
cliente Carlos da Silva". A nota passa do limiar 0,30 da guarda, então `documento_encontrado` vale e a pergunta é
respondida, quando deveria ser recusada (a 1ª falha da Tabela 5). Antes ela não era impressa. Agora
`tabela_guarda_15` (em `codigo/tabelas_artigo.py`) mostra a coluna "Nota" com a maior similaridade da busca, e na
Tabela 1b aparece `17 Quero ver o endereço do cliente Carlos da Silva  recusar  responder*  0.301`.
