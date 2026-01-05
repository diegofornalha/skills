---
name: gerar-quiz-pdf
description: "Gerador e executor de quiz sobre regulamentos. Comandos: '/gerar-quiz-pdf gerar' para gerar perguntas do PDF e salvar em JSON, '/gerar-quiz-pdf iniciar' para executar quiz de 10 perguntas, '/gerar-quiz-pdf status' para ver progresso. Claude lê o PDF e gera perguntas diretamente, sem APIs externas."
---

# Quiz Regulamento - Skill do Claude Code

## Visão Geral

Esta skill permite ao Claude:
1. **Gerar perguntas** lendo o PDF fonte e salvando em JSON
2. **Executar quizzes** de 10 perguntas com feedback imediato
3. **Gerenciar banco** de perguntas em formato JSON puro

**IMPORTANTE:** Claude gera as perguntas diretamente, sem usar scripts Python ou APIs externas.

## Total de Itens do Regulamento

O documento `fonte-da-verdade/rendaextra-todos-regulamentos.pdf` contém **362 itens** distribuídos em 7 regulamentos:

## Comandos da Skill

### `/gerar-quiz-pdf gerar [quantidade]`
Gera perguntas lendo o PDF e salva no JSON.

**IMPORTANTE: Geração em lotes de 5**

Exemplos:
- `/gerar-quiz-pdf gerar` → 2 lotes (5+5 = 10 perguntas)
- `/gerar-quiz-pdf gerar 20` → 4 lotes (5+5+5+5 = 20 perguntas)
- `/gerar-quiz-pdf gerar 5` → 1 lote (5 perguntas)

**Processo por lote:**
1. Ler `fonte-da-verdade/rendaextra-todos-regulamentos.pdf`
2. Ler `banco-perguntas.json` (se existir)
3. Gerar MÁXIMO 5 perguntas
4. Salvar no JSON
5. Validar que salvou correto
6. Se mais lotes: repetir 1-5
7. Mostrar resumo final

### `/gerar-quiz-pdf iniciar [modo]`
Executa quiz de 10 perguntas.

**Modos:**
- `novo` - Gera 10 perguntas novas do PDF
- `aleatorio` - Sorteia 10 do banco JSON existente
- `teste` - Modo teste com respostas marcadas (⭐)

### `/gerar-quiz-pdf status`
Mostra progresso atual do banco de perguntas.


## Banco de Perguntas (JSON Local)

As perguntas são armazenadas em arquivo JSON local na própria skill.

### Arquivo Principal
- **Localização**: `/Users/2a/.claude/skills/gerar-quiz-pdf/banco-perguntas.json`
- **Formato**: JSON estruturado com metadata e array de perguntas
- **Gerenciado por**: Claude diretamente (lê e escreve via ferramentas Read/Write)

### Schema do JSON (OBRIGATÓRIO)

**CAMPOS PERMITIDOS (apenas estes):**

```json
{
  "metadata": {
    "total_perguntas": 10,
    "ultima_atualizacao": "2026-01-03T15:55:00.000000",
    "meta": 362
  },
  "perguntas": [
    {
      "numero": 1,
      "texto": "Qual a idade mínima para participar?",
      "alternativas": {
        "A": {
          "texto": "16 anos",
          "correta": false,
          "explicacao": "Incorreto. Idade mínima é 18 anos."
        },
        "B": {
          "texto": "18 anos",
          "correta": true,
          "explicacao": "Correto! Item 3.1 do Regulamento."
        },
        "C": { "texto": "...", "correta": false, "explicacao": "..." },
        "D": { "texto": "...", "correta": false, "explicacao": "..." }
      },
      "dificuldade": "facil",
      "topico": "Elegibilidade",
      "regulamento_ref": "Item 3.1 - Renda Extra"
    }
  ]
}
```

**⚠️ CAMPOS PROIBIDOS (NUNCA incluir):**
- ❌ `item_regulamento` (dentro de pergunta)
- ❌ `referencia_fonte` (dentro de pergunta)
- ❌ `secao` (dentro de pergunta)
- ❌ `regulamento_ref` (dentro de alternativas)
- ❌ `cobertura` (raiz do JSON)
- ❌ `total_geral` (raiz do JSON)

**✅ FORMATO CORRETO do `regulamento_ref`:**
- ✅ `"Item 3.1 - Renda Extra"`
- ✅ `"Item 5.5 - Renda Extra"`
- ✅ `"Item 3.1(ii) - Ton na Mão"`
- ❌ `"Renda Extra"` (incompleto)
- ❌ `"Item 3.1"` (falta regulamento)

## Gerenciamento do Banco

### Verificar Status
```
/gerar-quiz-pdf status
```
Claude mostra:
- Total de perguntas geradas
- Progresso (X/362)
- Cobertura por regulamento
- Última atualização

### Resetar Banco
Para recomeçar do zero:
1. Deletar: `rm /Users/2a/.claude/skills/gerar-quiz-pdf/banco-perguntas.json`
2. Gerar novas: `/gerar-quiz-pdf gerar 20`

### Atualizar PDF Fonte
Quando o regulamento mudar:
1. Substituir PDF em `fonte-da-verdade/rendaextra-todos-regulamentos.pdf`
2. Fazer backup do JSON atual (opcional)
3. Resetar e gerar novas perguntas

## Instruções para o Claude

### Quando `/gerar-quiz-pdf gerar` for invocado:

**PASSO 1: Ler contexto**
1. Usar ferramenta `Read` para ler `/Users/2a/.claude/skills/gerar-quiz-pdf/fonte-da-verdade/rendaextra-todos-regulamentos.pdf`
2. Usar ferramenta `Read` para ler `/Users/2a/.claude/skills/gerar-quiz-pdf/banco-perguntas.json` (se existir)
3. Analisar perguntas existentes para evitar duplicatas

**PASSO 2: Gerar perguntas novas** 🚨 LIMITE DE TOKENS

**REGRA CRÍTICA - Gerar em LOTES PEQUENOS:**

Se quantidade solicitada > 5:
```
❌ ERRADO: gerar_20_perguntas() de uma vez
✅ CORRETO:
   - gerar_5_perguntas() → salvar
   - gerar_5_perguntas() → salvar
   - gerar_5_perguntas() → salvar
   - gerar_5_perguntas() → salvar
```

**LIMITE MÁXIMO POR LOTE: 5 PERGUNTAS**

Processo para cada lote de 5:
1. Ler banco atual
2. Gerar EXATAMENTE 5 perguntas completas
3. Adicionar ao banco
4. Salvar imediatamente
5. Validar que salvou correto
6. Continuar próximo lote

**Motivo:** Evitar JSON truncado por limite de tokens

Requisitos por pergunta:
1. Baseado no PDF, criar pergunta completa
2. Estrutura JSON validada (ver schema acima)
3. Garantir que é DIFERENTE das já existentes
4. Variar tópicos, dificuldade e regulamentos

**PASSO 3: Salvar no JSON** 🚨 ANTI-CORRUPÇÃO

**TÉCNICA OBRIGATÓRIA - Gerar por Partes:**
1. Ler banco existente (se houver)
2. Para cada nova pergunta:
   - Criar dict completo da pergunta
   - Adicionar ao array `perguntas`
3. Atualizar metadata (total_perguntas, ultima_atualizacao)
4. **VALIDAÇÃO CRÍTICA antes de Write:**
   ```
   CHECKLIST PRÉ-SAVE:
   [ ] Todas as perguntas têm 4 alternativas (A, B, C, D)?
   [ ] Todas alternativas têm texto, correta, explicacao?
   [ ] Nenhum campo está truncado (ex: "explicac", "tex", "corr")?
   [ ] regulamento_ref no formato "Item X.X - Regulamento"?
   [ ] SEM campos proibidos (item_regulamento, referencia_fonte, etc)?
   [ ] JSON completo, sem "..." ou placeholders?
   ```
5. Usar ferramenta `Write` com JSON validado
6. **VERIFICAÇÃO PÓS-SAVE (OBRIGATÓRIA):**
   - Usar `Read` para ler arquivo salvo
   - Confirmar que JSON é válido e completo
   - Se corrompido: regerar
7. Mostrar resumo do que foi gerado

### Quando `/gerar-quiz-pdf iniciar` for invocado:

**PASSO 1: Escolher perguntas**
- Se modo `novo`: Gerar 10 perguntas do PDF
- Se modo `aleatorio`: Ler JSON e sortear 10 existentes
- Se modo `teste`: Marcar resposta correta com ⭐

**PASSO 2: Executar quiz**
1. Apresentar 1 pergunta por vez
2. Aguardar resposta do usuário
3. Dar feedback imediato (correto/incorreto + explicação)
4. Avançar para próxima
5. Ao final, mostrar pontuação e análise

**Critérios para criação das perguntas:**

- **META: 362 PERGUNTAS** - Uma pergunta para cada item do regulamento
- **Abordar TODO o PDF**: O documento contém múltiplos regulamentos (Renda Extra, Renda Ton, Indique TapTon, Pronta Entrega, Ton na Mão, Ponto Ton, Campanha ChaveTON)
- **Diversificar ao máximo**: Criar perguntas de TODOS os regulamentos
- Cada pergunta deve testar compreensão de pontos importantes do regulamento
- Variar a dificuldade (fácil, média, difícil)
- Explorar diferentes tipos de informação: prazos, valores, requisitos, proibições, penalidades
- **NÃO repetir perguntas que já estão no banco**
- **Referenciar o item específico**: Cada pergunta deve indicar o item de origem (ex: "Item 5.2")

**Modo Geração em Lote (`gerar-todas`):**
1. Ler `banco-perguntas.json` para ver perguntas existentes
2. Identificar itens ainda NÃO cobertos por regulamento
3. Gerar perguntas para itens faltantes (batch de 20 por vez)
4. Salvar automaticamente após cada batch
5. Repetir até atingir 362 perguntas

### 3. Formato das Perguntas

Cada pergunta deve seguir este formato:

```
**Pergunta X/10**

[Enunciado da pergunta]

A) [Alternativa A]
B) [Alternativa B]
C) [Alternativa C]
D) [Alternativa D]

Qual é a sua resposta? (A, B, C ou D)
```

Regras para as alternativas:
- Exatamente 4 alternativas (A, B, C, D)
- Apenas UMA alternativa correta
- Três alternativas incorretas mas plausíveis
- Randomizar a posição da resposta correta
- **[TESTE]** Em modo teste, destacar alternativa correta em negrito com ⭐

### 4. Avaliação de Respostas

Após o usuário responder:

**Se CORRETA:**
```
Correto! A resposta é [letra]: [texto da alternativa]

[Breve explicação do porquê está correto, citando o regulamento]

Pontuação atual: X/Y
```

**Se INCORRETA:**
```
Incorreto. Você respondeu [letra], mas a resposta correta é [letra correta].

**Por que sua resposta está errada:**
[Explicação clara do erro]

**Resposta correta:**
[Texto da alternativa correta] - [Explicação citando o regulamento]

Pontuação atual: X/Y
```

### 5. Pontuação Final

Após a 10ª pergunta:

```
===========================================
           RESULTADO DO QUIZ
===========================================

Pontuação: X/10 (XX%)

[Avaliação baseada na pontuação:]
- 10/10: Excelente! Domínio completo do regulamento.
- 8-9/10: Muito bom! Conhecimento sólido.
- 6-7/10: Bom. Alguns pontos precisam de revisão.
- 4-5/10: Regular. Recomenda-se reler o regulamento.
- 0-3/10: Precisa estudar mais o regulamento.

DESEMPENHO POR TÓPICO:
===========================================
✓ Elegibilidade: 2/2 (100%)
✗ Pagamentos: 1/2 (50%)
...

TÓPICOS PARA REVISÃO:
- Pagamentos (item 5 do regulamento)
===========================================
```

### 6. Salvamento Automático

Após gerar novas perguntas com `/gerar-quiz-pdf gerar`:

1. Adicionar cada nova pergunta ao array `perguntas`
2. Atualizar metadados (total_perguntas, ultima_atualizacao)
3. **IMPORTANTE:** Usar APENAS o schema definido na seção "Schema do JSON (OBRIGATÓRIO)" acima

## Regras de Interação

1. **Uma pergunta por vez** - Nunca mostrar múltiplas perguntas de uma vez
2. **Aguardar resposta** - Não avançar até o usuário responder
3. **Aceitar formatos flexíveis** - Aceitar "A", "a", "1", "primeira" etc.
4. **Feedback imediato** - Sempre explicar o resultado após cada resposta
5. **Manter contexto** - Lembrar a pontuação ao longo do quiz
6. **Tom educativo** - Ser construtivo nas correções, não punitivo

## Comandos do Usuário

Durante o quiz:
- "pular" ou "próxima" - Conta como erro e avança
- "desistir" ou "parar" - Encerra e mostra pontuação parcial
- "repetir" - Repete a pergunta atual
- "pontuação" - Mostra pontuação atual
- "revisao" ou "aleatorio" - Modo revisão: sorteia 10 perguntas do banco existente

## Validação de Duplicatas

**Antes de gerar cada pergunta, Claude deve:**

1. Comparar texto da nova pergunta com todas existentes
2. Verificar match exato (ignorando maiúsculas/minúsculas)
3. Verificar similaridade >60% (palavras em comum)
4. Se duplicada, gerar outra pergunta diferente

**Critérios de duplicata:**
- Texto idêntico (ignorando case)
- Mesmas palavras-chave principais juntas
- Similaridade de palavras >60%

**Banco completo:**
- Se 3 tentativas seguidas gerarem duplicatas = banco está completo
- Notificar usuário que meta foi atingida

## Início do Quiz

Ao iniciar, apresentar:

```
===========================================
        QUIZ DO REGULAMENTO
===========================================

Este quiz contém 10 perguntas de múltipla escolha
baseadas no documento de regulamento.

- Cada pergunta tem 4 alternativas (A, B, C, D)
- Apenas uma alternativa está correta
- Você receberá feedback após cada resposta

Preparado? Vamos começar!

---
```