# Roteiro do instrutor (180 min)

Ideia central: **o contrato vem antes do código**, seja o código escrito por você ou por uma IA.

| Hora | Bloco | O que acontece | Critério de pronto |
|---|---|---|---|
| 0:00 | 1. O que é uma requisição (20 min) | Turma abre a API pronta no navegador (`/radares`, `/radares/1`, `/radares/999`) e olha a aba Rede do DevTools: método, rota, status, JSON. Enquanto isso, todos criam a conta no GitHub | Cada um diz o status de uma chamada |
| 0:20 | 2. GitHub, parte 1 (20 min) | Tour pelo repositório: README, arquivos, ramo `gabarito`, commits. Fork. Code → Download ZIP ou Codespaces. Ambiente no ar | `/docs` abre na máquina do aluno |
| 0:40 | 3. O contrato (15 min) | No quadro, a turma preenche a tabela das rotas 1 a 3 antes de ver o `CONTRATO.md` | Tabela do quadro bate com o arquivo |
| 0:55 | 4. À mão (40 min) | Passo 1 (GET lista), passo 2 (GET por id + 404), passo 3 (POST + 422). Você digita, a turma digita junto, e provoca os erros de propósito | 201 no POST e 422 com `limite_kmh: 500` |
| 1:35 | Intervalo (10 min) | | |
| 1:45 | 5. Com IA (45 min) | `PROMPTS.md`: testes a partir do contrato (falham), depois o código (passam), depois a revisão com a lista | `pytest` verde e lista de revisão marcada |
| 2:30 | 6. A pergunta do carro (15 min) | Passo 5: `/radares/proximos`. Mostre o bug da ordem das rotas. Demonstração do projeto do notificador | Rodoviária devolve os radares 6 e 5 |
| 2:45 | 7. GitHub, parte 2 e fecho (15 min) | Cada um faz o commit do seu `main.py` no fork. O que vem depois: banco, autenticação, deploy | Commit do aluno aparece no histórico |

## Decisão de ambiente (aos 0:30)

Dê 10 minutos para o caminho local. Se mais de um quarto da sala estiver travado, leve
**todos** para o Codespaces (ou para o Colab, se as contas do GitHub não saírem). Ensinar
um caminho só é melhor que ensinar três.

## Erros para provocar de propósito

| Onde | Como | O que ensina |
|---|---|---|
| Passo 2 | `/radares/abc` | 422: o servidor valida o tipo sozinho |
| Passo 3 | POST sem o campo `via` | 422 com a lista de campos errados |
| Passo 3 | Reiniciar o servidor depois de um POST | Os dados estão na memória, por isso somem |
| Passo 4 | Rodar os testes antes do código | Teste vermelho primeiro é o normal |
| Passo 5 | Declarar `/radares/proximos` depois de `/radares/{radar_id}` | A ordem das rotas importa: vira 422 |

## Antes da aula

- [ ] Subir o repositório no seu GitHub (ramos `main` e `gabarito`, com as tags)
- [ ] Rodar `pip install -r requirements.txt` em uma máquina do laboratório
- [ ] Testar um Codespace e o notebook do Colab a partir do seu repositório
- [ ] Deixar a API pronta acessível para o bloco 1 (servidor público ou o Mac na rede da sala)
- [ ] Conferir se o laboratório abre github.com, colab.research.google.com e o assistente de IA que a turma vai usar
