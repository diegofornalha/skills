---
name: criador-de-skills
description: Guia para criar skills eficazes. Esta skill deve ser usada quando usuários desejam criar uma nova skill (ou atualizar uma skill existente) que estende as capacidades do Claude com conhecimento especializado, fluxos de trabalho ou integrações de ferramentas.
license: Termos completos em LICENSE.txt
---

# Criador de Skills

Esta skill fornece orientação para criar skills eficazes.

## Sobre Skills

Skills são pacotes modulares e autocontidos que estendem as capacidades do Claude fornecendo conhecimento especializado, fluxos de trabalho e ferramentas. Pense nelas como "guias de integração" para domínios ou tarefas específicas—elas transformam o Claude de um agente de propósito geral em um agente especializado equipado com conhecimento procedimental que nenhum modelo pode possuir completamente.

### O Que as Skills Fornecem

1. **Fluxos de trabalho especializados** - Procedimentos multi-etapas para domínios específicos
2. **Integrações de ferramentas** - Instruções para trabalhar com formatos de arquivo específicos ou APIs
3. **Expertise de domínio** - Conhecimento específico da empresa, esquemas, lógica de negócio
4. **Recursos empacotados** - Scripts, referências e assets para tarefas complexas e repetitivas

### Anatomia de uma Skill

Toda skill consiste em um arquivo SKILL.md obrigatório e recursos empacotados opcionais:

```
nome-da-skill/
├── SKILL.md (obrigatório)
│   ├── Metadados YAML frontmatter (obrigatório)
│   │   ├── name: (obrigatório)
│   │   └── description: (obrigatório)
│   └── Instruções em Markdown (obrigatório)
└── Recursos Empacotados (opcional)
    ├── scripts/          - Código executável (Python/Bash/etc.)
    ├── references/       - Documentação para ser carregada no contexto conforme necessário
    └── assets/           - Arquivos usados na saída (templates, ícones, fontes, etc.)
```

#### SKILL.md (obrigatório)

**Qualidade dos Metadados:** O `name` e `description` no YAML frontmatter determinam quando o Claude usará a skill. Ser específico sobre o que a skill faz e quando usá-la. Usar a terceira pessoa (ex: "Esta skill deve ser usada quando..." ao invés de "Use esta skill quando...").

#### Recursos Empacotados (opcional)

##### Scripts (`scripts/`)

Código executável (Python/Bash/etc.) para tarefas que requerem confiabilidade determinística ou são repetidamente reescritas.

- **Quando incluir**: Quando o mesmo código está sendo reescrito repetidamente ou confiabilidade determinística é necessária
- **Exemplo**: `scripts/rotacionar_pdf.py` para tarefas de rotação de PDF
- **Benefícios**: Eficiente em tokens, determinístico, pode ser executado sem carregar no contexto
- **Nota**: Scripts ainda podem precisar ser lidos pelo Claude para ajustes ou adaptações específicas do ambiente

##### References (`references/`)

Documentação e material de referência destinados a serem carregados conforme necessário no contexto para informar o processo e pensamento do Claude.

- **Quando incluir**: Para documentação que o Claude deve referenciar enquanto trabalha
- **Exemplos**: `references/financas.md` para esquemas financeiros, `references/mnda.md` para template de NDA da empresa, `references/politicas.md` para políticas da empresa, `references/api_docs.md` para especificações de API
- **Casos de uso**: Esquemas de banco de dados, documentação de API, conhecimento de domínio, políticas da empresa, guias detalhados de fluxo de trabalho
- **Benefícios**: Mantém o SKILL.md enxuto, carregado apenas quando o Claude determina que é necessário
- **Melhor prática**: Se os arquivos são grandes (>10k palavras), incluir padrões de busca grep no SKILL.md
- **Evitar duplicação**: Informação deve estar em SKILL.md OU em arquivos references, não em ambos. Preferir arquivos references para informações detalhadas a menos que seja realmente essencial para a skill—isso mantém o SKILL.md enxuto enquanto torna a informação descobrível sem ocupar a janela de contexto. Manter apenas instruções procedurais essenciais e orientação de fluxo de trabalho no SKILL.md; mover material de referência detalhado, esquemas e exemplos para arquivos references.

##### Assets (`assets/`)

Arquivos não destinados a serem carregados no contexto, mas sim usados na saída que o Claude produz.

- **Quando incluir**: Quando a skill precisa de arquivos que serão usados na saída final
- **Exemplos**: `assets/logo.png` para assets de marca, `assets/slides.pptx` para templates PowerPoint, `assets/frontend-template/` para boilerplate HTML/React, `assets/fonte.ttf` para tipografia
- **Casos de uso**: Templates, imagens, ícones, código boilerplate, fontes, documentos de exemplo que são copiados ou modificados
- **Benefícios**: Separa recursos de saída da documentação, permite que o Claude use arquivos sem carregá-los no contexto

### Princípio de Design de Divulgação Progressiva

Skills usam um sistema de carregamento de três níveis para gerenciar o contexto eficientemente:

1. **Metadados (name + description)** - Sempre no contexto (~100 palavras)
2. **Corpo do SKILL.md** - Quando a skill é acionada (<5k palavras)
3. **Recursos empacotados** - Conforme necessário pelo Claude (Ilimitado*)

*Ilimitado porque scripts podem ser executados sem ler na janela de contexto.

## Processo de Criação de Skills

Para criar uma skill, seguir o "Processo de Criação de Skills" em ordem, pulando etapas apenas se houver uma razão clara de por que não são aplicáveis.

### Etapa 1: Entendendo a Skill com Exemplos Concretos

Pular esta etapa apenas quando os padrões de uso da skill já estão claramente entendidos. Ela permanece valiosa mesmo ao trabalhar com uma skill existente.

Para criar uma skill eficaz, entender claramente exemplos concretos de como a skill será usada. Este entendimento pode vir de exemplos diretos do usuário ou exemplos gerados que são validados com feedback do usuário.

Por exemplo, ao construir uma skill de editor-de-imagem, perguntas relevantes incluem:

- "Qual funcionalidade a skill de editor-de-imagem deve suportar? Edição, rotação, algo mais?"
- "Pode dar alguns exemplos de como esta skill seria usada?"
- "Posso imaginar usuários pedindo coisas como 'Remova o olho vermelho desta imagem' ou 'Rotacione esta imagem'. Há outras formas que você imagina esta skill sendo usada?"
- "O que um usuário diria que deveria acionar esta skill?"

Para evitar sobrecarregar os usuários, evitar fazer muitas perguntas em uma única mensagem. Começar com as perguntas mais importantes e fazer o acompanhamento conforme necessário para melhor eficácia.

Concluir esta etapa quando houver um senso claro da funcionalidade que a skill deve suportar.

### Etapa 2: Planejando o Conteúdo Reutilizável da Skill

Para transformar exemplos concretos em uma skill eficaz, analisar cada exemplo:

1. Considerando como executar o exemplo do zero
2. Identificando quais scripts, referências e assets seriam úteis ao executar esses fluxos de trabalho repetidamente

**Exemplo:** Ao construir uma skill `editor-pdf` para lidar com consultas como "Me ajude a rotacionar este PDF", a análise mostra:

1. Rotacionar um PDF requer reescrever o mesmo código cada vez
2. Um script `scripts/rotacionar_pdf.py` seria útil para armazenar na skill

**Exemplo:** Ao projetar uma skill `construtor-webapp-frontend` para consultas como "Construa um app de tarefas" ou "Construa um dashboard para rastrear meus passos", a análise mostra:

1. Escrever uma webapp frontend requer o mesmo boilerplate HTML/React cada vez
2. Um template `assets/hello-world/` contendo os arquivos de projeto boilerplate HTML/React seria útil

**Exemplo:** Ao construir uma skill `big-query` para lidar com consultas como "Quantos usuários fizeram login hoje?", a análise mostra:

1. Consultar BigQuery requer redescobrir os esquemas e relacionamentos das tabelas cada vez
2. Um arquivo `references/esquema.md` documentando os esquemas das tabelas seria útil

Para estabelecer o conteúdo da skill, analisar cada exemplo concreto para criar uma lista dos recursos reutilizáveis a incluir: scripts, referências e assets.

### Etapa 3: Inicializando a Skill

Neste ponto, é hora de realmente criar a skill.

Pular esta etapa apenas se a skill sendo desenvolvida já existe, e iteração ou empacotamento é necessário. Neste caso, continuar para a próxima etapa.

Ao criar uma nova skill do zero, sempre executar o script `init_skill.py`. O script gera convenientemente um novo diretório de template de skill que automaticamente inclui tudo que uma skill requer, tornando o processo de criação muito mais eficiente e confiável.

**Uso:**

```bash
scripts/init_skill.py <nome-da-skill> --path <diretorio-de-saida>
```

O script:

- Cria o diretório da skill no caminho especificado
- Gera um template SKILL.md com frontmatter adequado e placeholders TODO
- Cria diretórios de recursos exemplo: `scripts/`, `references/` e `assets/`
- Adiciona arquivos exemplo em cada diretório que podem ser personalizados ou deletados

Após a inicialização, personalizar ou remover os arquivos SKILL.md gerados e arquivos exemplo conforme necessário.

### Etapa 4: Editar a Skill

Ao editar a skill (recém-gerada ou existente), lembrar que a skill está sendo criada para outra instância do Claude usar. Focar em incluir informações que seriam benéficas e não óbvias para o Claude. Considerar qual conhecimento procedimental, detalhes específicos do domínio ou assets reutilizáveis ajudariam outra instância do Claude a executar essas tarefas mais efetivamente.

#### Começar com o Conteúdo Reutilizável da Skill

Para começar a implementação, iniciar com os recursos reutilizáveis identificados acima: arquivos `scripts/`, `references/` e `assets/`. Note que esta etapa pode requerer entrada do usuário. Por exemplo, ao implementar uma skill `diretrizes-de-marca`, o usuário pode precisar fornecer assets de marca ou templates para armazenar em `assets/`, ou documentação para armazenar em `references/`.

Também, deletar quaisquer arquivos e diretórios exemplo não necessários para a skill. O script de inicialização cria arquivos exemplo em `scripts/`, `references/` e `assets/` para demonstrar a estrutura, mas a maioria das skills não precisará de todos eles.

#### Atualizar SKILL.md

**Estilo de Escrita:** Escrever toda a skill usando **forma imperativa/infinitiva** (instruções com verbo primeiro), não segunda pessoa. Usar linguagem objetiva e instrucional (ex: "Para realizar X, fazer Y" ao invés de "Você deve fazer X" ou "Se você precisar fazer X"). Isso mantém consistência e clareza para consumo por IA.

Para completar o SKILL.md, responder às seguintes perguntas:

1. Qual é o propósito da skill, em algumas frases?
2. Quando a skill deve ser usada?
3. Na prática, como o Claude deve usar a skill? Todo conteúdo reutilizável desenvolvido acima deve ser referenciado para que o Claude saiba como usá-los.

### Etapa 5: Empacotando uma Skill

Uma vez que a skill está pronta, ela deve ser empacotada em um arquivo zip distribuível que é compartilhado com o usuário. O processo de empacotamento automaticamente valida a skill primeiro para garantir que atenda todos os requisitos:

```bash
scripts/package_skill.py <caminho/para/pasta-da-skill>
```

Especificação opcional do diretório de saída:

```bash
scripts/package_skill.py <caminho/para/pasta-da-skill> ./dist
```

O script de empacotamento irá:

1. **Validar** a skill automaticamente, verificando:
   - Formato YAML frontmatter e campos obrigatórios
   - Convenções de nomenclatura da skill e estrutura de diretório
   - Completude e qualidade da descrição
   - Organização de arquivos e referências de recursos

2. **Empacotar** a skill se a validação passar, criando um arquivo zip nomeado após a skill (ex: `minha-skill.zip`) que inclui todos os arquivos e mantém a estrutura de diretório adequada para distribuição.

Se a validação falhar, o script reportará os erros e sairá sem criar um pacote. Corrigir quaisquer erros de validação e executar o comando de empacotamento novamente.

### Etapa 6: Iterar

Após testar a skill, os usuários podem solicitar melhorias. Frequentemente isso acontece logo após usar a skill, com contexto fresco de como a skill performou.

**Fluxo de trabalho de iteração:**
1. Usar a skill em tarefas reais
2. Notar dificuldades ou ineficiências
3. Identificar como SKILL.md ou recursos empacotados devem ser atualizados
4. Implementar mudanças e testar novamente
