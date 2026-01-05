# 📥 Como Importar para o Supabase

## ✅ FORMATO JÁ ESTÁ CORRETO!

O arquivo `banco-perguntas.json` está **100% compatível** com o schema do Supabase.
Todas as 10 perguntas passaram na validação Pydantic.

---

## 🚀 OPÇÃO 1: Script Python (Recomendado)

### 1. Instalar cliente Supabase:
```bash
pip install supabase
```

### 2. Configurar credenciais:
```bash
export SUPABASE_URL='https://seu-projeto.supabase.co'
export SUPABASE_KEY='sua-chave-aqui'
```

### 3. Executar importação:
```bash
cd /Users/2a/.claude/skills/gerar-quiz-pdf
python3 importar-supabase.py
```

---

## 🔧 OPÇÃO 2: Via API REST

```bash
curl -X POST 'https://seu-projeto.supabase.co/rest/v1/perguntas' \
  -H "apikey: SUA_CHAVE" \
  -H "Content-Type: application/json" \
  -H "Prefer: return=minimal" \
  -d @banco-perguntas.json
```

---

## 📊 OPÇÃO 3: Via Dashboard Supabase

1. Acesse o dashboard do Supabase
2. Vá em **Table Editor** → `perguntas`
3. Clique em **Insert** → **Insert row**
4. Cole o JSON de cada pergunta

---

## 🗂️ Schema da Tabela

Certifique-se que a tabela `perguntas` tem esta estrutura:

```sql
CREATE TABLE perguntas (
  id BIGSERIAL PRIMARY KEY,
  numero INTEGER NOT NULL,
  texto TEXT NOT NULL,
  alternativas JSONB NOT NULL,
  dificuldade TEXT NOT NULL CHECK (dificuldade IN ('facil', 'media', 'dificil')),
  topico TEXT NOT NULL,
  regulamento_ref TEXT NOT NULL,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Índices para performance
CREATE INDEX idx_perguntas_numero ON perguntas(numero);
CREATE INDEX idx_perguntas_topico ON perguntas(topico);
CREATE INDEX idx_perguntas_dificuldade ON perguntas(dificuldade);
```

---

## ✅ ESTRUTURA DO JSON

Cada pergunta tem este formato (JÁ COMPATÍVEL):

```json
{
  "numero": 1,
  "texto": "Qual idade mínima para participar do Renda Extra?",
  "alternativas": {
    "A": {
      "texto": "16 anos",
      "correta": false,
      "explicacao": "Incorreto. Mínimo 18 anos."
    },
    "B": {
      "texto": "18 anos",
      "correta": true,
      "explicacao": "Correto! Item 3.1: maior ou igual a 18 anos."
    },
    "C": {
      "texto": "21 anos",
      "correta": false,
      "explicacao": "Incorreto. É 18 anos."
    },
    "D": {
      "texto": "Sem mínimo",
      "correta": false,
      "explicacao": "Incorreto. Mínimo 18 anos."
    }
  },
  "dificuldade": "facil",
  "topico": "Elegibilidade",
  "regulamento_ref": "Item 3.1 - Renda Extra"
}
```

---

## 🎯 VALIDAÇÕES AUTOMÁTICAS

O campo `alternativas` é JSONB, então o Supabase aceita diretamente:
- ✅ 4 alternativas (A, B, C, D)
- ✅ Cada alternativa tem: texto, correta, explicacao
- ✅ Apenas 1 alternativa com correta=true

O campo `dificuldade` tem CHECK constraint:
- ✅ Aceita apenas: 'facil', 'media', 'dificil'
- ❌ Rejeita: 'fácil', 'médio', 'easy', etc

---

## 🔍 VERIFICAR IMPORTAÇÃO

Após importar, verifique:

```sql
-- Contar perguntas
SELECT COUNT(*) FROM perguntas;

-- Ver primeira pergunta
SELECT * FROM perguntas WHERE numero = 1;

-- Verificar distribuição por tópico
SELECT topico, COUNT(*) as total
FROM perguntas
GROUP BY topico
ORDER BY total DESC;
```

---

## 🎉 PRONTO!

Seu JSON está 100% pronto para importar. Zero ajustes necessários!
