# Contrato da API de Radares

O contrato vem antes do código. Ele diz o que o cliente pede e o que o servidor responde.
Quem escreve o código (você ou uma IA) precisa obedecer a esta tabela, e os testes conferem se obedeceu.

## A entidade: Radar

| Campo | Tipo | Regra |
|---|---|---|
| `id` | inteiro | Definido pelo servidor. O cliente nunca envia |
| `via` | texto | Pelo menos 2 caracteres |
| `sentido` | texto | Pelo menos 2 caracteres (ex.: `Norte`) |
| `lat` | decimal | Entre -90 e 90 |
| `lon` | decimal | Entre -180 e 180 |
| `limite_kmh` | inteiro | Entre 10 e 120 |
| `tipo` | texto | Um de: `fixo`, `redutor`, `avanco_sinal` |

## As rotas

| # | Método | Rota | Entrada | Sucesso | Erros |
|---|---|---|---|---|---|
| 1 | GET | `/radares` | Query opcional `via` (trecho do nome, sem diferenciar maiúsculas) | 200 + lista de radares (vazia se nada casar) | — |
| 2 | GET | `/radares/{id}` | `id` inteiro no caminho | 200 + o radar | 404 se não existe; 422 se `id` não é número |
| 3 | POST | `/radares` | Corpo JSON com todos os campos, menos `id` | 201 + o radar criado, com `id` novo | 422 se o corpo é inválido |
| 4 | PUT | `/radares/{id}` | `id` no caminho + corpo JSON completo, sem `id` | 200 + o radar substituído, com o mesmo `id` | 404 se não existe; 422 se o corpo é inválido |
| 5 | DELETE | `/radares/{id}` | `id` no caminho | 204, sem corpo | 404 se não existe |
| 6 | GET | `/radares/proximos` | Query `lat` e `lon` obrigatórias; `raio_km` opcional (padrão 2, maior que 0, até 50) | 200 + radares dentro do raio, cada um com `distancia_km`, do mais perto ao mais longe | 422 se faltar `lat` ou `lon`, ou se algum valor for inválido |

## Como ler um status

| Faixa | Significa | Exemplos daqui |
|---|---|---|
| 2xx | Deu certo | 200 OK, 201 Criado, 204 Sem conteúdo |
| 4xx | O cliente errou | 404 Não encontrado, 422 Dados inválidos |
| 5xx | O servidor errou | 500 (um bug nosso) |
