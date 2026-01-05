#!/usr/bin/env python3
"""
Inicializador de Skills - Cria uma nova skill a partir de template

Uso:
    inicializar_skill.py <nome-da-skill> --path <caminho>

Exemplos:
    inicializar_skill.py minha-nova-skill --path skills/publico
    inicializar_skill.py auxiliar-api --path skills/privado
    inicializar_skill.py skill-customizada --path /local/customizado
"""

import sys
from pathlib import Path


SKILL_TEMPLATE = """---
name: {skill_name}
description: "[TODO: Explicação completa e informativa do que a skill faz e quando usá-la. Incluir QUANDO usar esta skill - cenários específicos, tipos de arquivo ou tarefas que a acionam.]"
---

# {skill_title}

## Visão Geral

[TODO: 1-2 frases explicando o que esta skill permite]

## Estruturando Esta Skill

[TODO: Escolher a estrutura que melhor se adequa ao propósito desta skill. Padrões comuns:

**1. Baseada em Fluxo de Trabalho** (melhor para processos sequenciais)
- Funciona bem quando há procedimentos passo a passo claros
- Exemplo: Skill DOCX com "Árvore de Decisão" → "Leitura" → "Criação" → "Edição"
- Estrutura: ## Visão Geral → ## Árvore de Decisão → ## Etapa 1 → ## Etapa 2...

**2. Baseada em Tarefas** (melhor para coleções de ferramentas)
- Funciona bem quando a skill oferece diferentes operações/capacidades
- Exemplo: Skill PDF com "Início Rápido" → "Mesclar PDFs" → "Dividir PDFs" → "Extrair Texto"
- Estrutura: ## Visão Geral → ## Início Rápido → ## Categoria de Tarefa 1 → ## Categoria de Tarefa 2...

**3. Referência/Diretrizes** (melhor para padrões ou especificações)
- Funciona bem para diretrizes de marca, padrões de código ou requisitos
- Exemplo: Estilização de marca com "Diretrizes" → "Cores" → "Tipografia" → "Recursos"
- Estrutura: ## Visão Geral → ## Diretrizes → ## Especificações → ## Uso...

**4. Baseada em Capacidades** (melhor para sistemas integrados)
- Funciona bem quando a skill fornece múltiplos recursos inter-relacionados
- Exemplo: Gestão de Produto com "Capacidades Principais" → lista de capacidades numeradas
- Estrutura: ## Visão Geral → ## Capacidades Principais → ### 1. Recurso → ### 2. Recurso...

Padrões podem ser misturados e combinados conforme necessário. A maioria das skills combina padrões (ex: começar com baseada em tarefas, adicionar fluxo de trabalho para operações complexas).

Deletar toda esta seção "Estruturando Esta Skill" quando terminar - é apenas orientação.]

## [TODO: Substituir com a primeira seção principal baseada na estrutura escolhida]

[TODO: Adicionar conteúdo aqui. Ver exemplos em skills existentes:
- Amostras de código para skills técnicas
- Árvores de decisão para fluxos de trabalho complexos
- Exemplos concretos com requisições realistas de usuários
- Referências a scripts/templates/referências conforme necessário]

## Recursos

Esta skill inclui diretórios de recursos exemplo que demonstram como organizar diferentes tipos de recursos empacotados:

### scripts/
Código executável (Python/Bash/etc.) que pode ser executado diretamente para realizar operações específicas.

**Exemplos de outras skills:**
- Skill PDF: `preencher_campos.py`, `extrair_info_formulario.py` - utilitários para manipulação de PDF
- Skill DOCX: `documento.py`, `utilitarios.py` - módulos Python para processamento de documentos

**Apropriado para:** Scripts Python, scripts shell ou qualquer código executável que realiza automação, processamento de dados ou operações específicas.

**Nota:** Scripts podem ser executados sem carregar no contexto, mas ainda podem ser lidos pelo Claude para ajustes ou adaptações de ambiente.

### references/
Documentação e material de referência destinados a serem carregados no contexto para informar o processo e pensamento do Claude.

**Exemplos de outras skills:**
- Gestão de produto: `comunicacao.md`, `construcao_contexto.md` - guias detalhados de fluxo de trabalho
- BigQuery: Documentação de referência de API e exemplos de consulta
- Finanças: Documentação de esquemas, políticas da empresa

**Apropriado para:** Documentação aprofundada, referências de API, esquemas de banco de dados, guias abrangentes ou qualquer informação detalhada que o Claude deve referenciar enquanto trabalha.

### assets/
Arquivos não destinados a serem carregados no contexto, mas sim usados na saída que o Claude produz.

**Exemplos de outras skills:**
- Diretrizes de marca: Arquivos de template PowerPoint (.pptx), arquivos de logo
- Construtor frontend: Diretórios de projeto boilerplate HTML/React
- Tipografia: Arquivos de fonte (.ttf, .woff2)

**Apropriado para:** Templates, código boilerplate, templates de documentos, imagens, ícones, fontes ou quaisquer arquivos destinados a serem copiados ou usados na saída final.

---

**Quaisquer diretórios desnecessários podem ser deletados.** Nem toda skill requer todos os três tipos de recursos.
"""

EXEMPLO_SCRIPT = '''#!/usr/bin/env python3
"""
Script auxiliar exemplo para {skill_name}

Este é um script placeholder que pode ser executado diretamente.
Substituir com implementação real ou deletar se não necessário.

Exemplo de scripts reais de outras skills:
- pdf/scripts/preencher_campos.py - Preenche campos de formulário PDF
- pdf/scripts/converter_pdf_para_imagens.py - Converte páginas PDF em imagens
"""

def main():
    print("Este é um script exemplo para {skill_name}")
    # TODO: Adicionar lógica real do script aqui
    # Isso poderia ser processamento de dados, conversão de arquivos, chamadas de API, etc.

if __name__ == "__main__":
    main()
'''

EXEMPLO_REFERENCIA = """# Documentação de Referência para {skill_title}

Este é um placeholder para documentação de referência detalhada.
Substituir com conteúdo de referência real ou deletar se não necessário.

Exemplo de docs de referência reais de outras skills:
- gestao-produto/references/comunicacao.md - Guia abrangente para atualizações de status
- gestao-produto/references/construcao_contexto.md - Aprofundamento em coleta de contexto
- bigquery/references/ - Referências de API e exemplos de consultas

## Quando Docs de Referência São Úteis

Docs de referência são ideais para:
- Documentação abrangente de API
- Guias detalhados de fluxo de trabalho
- Processos complexos multi-etapas
- Informação muito longa para o SKILL.md principal
- Conteúdo que só é necessário para casos de uso específicos

## Sugestões de Estrutura

### Exemplo de Referência de API
- Visão Geral
- Autenticação
- Endpoints com exemplos
- Códigos de erro
- Limites de taxa

### Exemplo de Guia de Fluxo de Trabalho
- Pré-requisitos
- Instruções passo a passo
- Padrões comuns
- Solução de problemas
- Melhores práticas
"""

EXEMPLO_ASSET = """# Arquivo de Asset Exemplo

Este placeholder representa onde arquivos de assets seriam armazenados.
Substituir com arquivos de assets reais (templates, imagens, fontes, etc.) ou deletar se não necessário.

Arquivos de assets NÃO são destinados a serem carregados no contexto, mas sim usados
na saída que o Claude produz.

Exemplo de arquivos de assets de outras skills:
- Diretrizes de marca: logo.png, template_slides.pptx
- Construtor frontend: diretório hello-world/ com boilerplate HTML/React
- Tipografia: fonte-customizada.ttf, familia-fonte.woff2
- Dados: dados_exemplo.csv, dataset_teste.json

## Tipos Comuns de Assets

- Templates: .pptx, .docx, diretórios boilerplate
- Imagens: .png, .jpg, .svg, .gif
- Fontes: .ttf, .otf, .woff, .woff2
- Código boilerplate: Diretórios de projeto, arquivos iniciais
- Ícones: .ico, .svg
- Arquivos de dados: .csv, .json, .xml, .yaml

Nota: Este é um placeholder de texto. Assets reais podem ser qualquer tipo de arquivo.
"""


def titulo_da_skill(skill_name):
    """Converte nome-da-skill para Título da Skill para exibição."""
    return ' '.join(word.capitalize() for word in skill_name.split('-'))


def inicializar_skill(skill_name, path):
    """
    Inicializa um novo diretório de skill com template SKILL.md.

    Args:
        skill_name: Nome da skill
        path: Caminho onde o diretório da skill deve ser criado

    Returns:
        Caminho para o diretório criado, ou None se erro
    """
    # Determinar caminho do diretório da skill
    skill_dir = Path(path).resolve() / skill_name

    # Verificar se o diretório já existe
    if skill_dir.exists():
        print(f"❌ Erro: Diretório da skill já existe: {skill_dir}")
        return None

    # Criar diretório da skill
    try:
        skill_dir.mkdir(parents=True, exist_ok=False)
        print(f"✅ Diretório da skill criado: {skill_dir}")
    except Exception as e:
        print(f"❌ Erro ao criar diretório: {e}")
        return None

    # Criar SKILL.md a partir do template
    skill_title = titulo_da_skill(skill_name)
    skill_content = SKILL_TEMPLATE.format(
        skill_name=skill_name,
        skill_title=skill_title
    )

    skill_md_path = skill_dir / 'SKILL.md'
    try:
        skill_md_path.write_text(skill_content)
        print("✅ SKILL.md criado")
    except Exception as e:
        print(f"❌ Erro ao criar SKILL.md: {e}")
        return None

    # Criar diretórios de recursos com arquivos exemplo
    try:
        # Criar diretório scripts/ com script exemplo
        scripts_dir = skill_dir / 'scripts'
        scripts_dir.mkdir(exist_ok=True)
        exemplo_script = scripts_dir / 'exemplo.py'
        exemplo_script.write_text(EXEMPLO_SCRIPT.format(skill_name=skill_name))
        exemplo_script.chmod(0o755)
        print("✅ scripts/exemplo.py criado")

        # Criar diretório references/ com doc de referência exemplo
        references_dir = skill_dir / 'references'
        references_dir.mkdir(exist_ok=True)
        exemplo_referencia = references_dir / 'referencia_api.md'
        exemplo_referencia.write_text(EXEMPLO_REFERENCIA.format(skill_title=skill_title))
        print("✅ references/referencia_api.md criado")

        # Criar diretório assets/ com placeholder de asset exemplo
        assets_dir = skill_dir / 'assets'
        assets_dir.mkdir(exist_ok=True)
        exemplo_asset = assets_dir / 'asset_exemplo.txt'
        exemplo_asset.write_text(EXEMPLO_ASSET)
        print("✅ assets/asset_exemplo.txt criado")
    except Exception as e:
        print(f"❌ Erro ao criar diretórios de recursos: {e}")
        return None

    # Imprimir próximos passos
    print(f"\n✅ Skill '{skill_name}' inicializada com sucesso em {skill_dir}")
    print("\nPróximos passos:")
    print("1. Editar SKILL.md para completar os itens TODO e atualizar a descrição")
    print("2. Personalizar ou deletar os arquivos exemplo em scripts/, references/ e assets/")
    print("3. Executar o validador quando pronto para verificar a estrutura da skill")

    return skill_dir


def main():
    if len(sys.argv) < 4 or sys.argv[2] != '--path':
        print("Uso: inicializar_skill.py <nome-da-skill> --path <caminho>")
        print("\nRequisitos do nome da skill:")
        print("  - Identificador hyphen-case (ex: 'analisador-dados')")
        print("  - Apenas letras minúsculas, dígitos e hífens")
        print("  - Máximo 40 caracteres")
        print("  - Deve corresponder exatamente ao nome do diretório")
        print("\nExemplos:")
        print("  inicializar_skill.py minha-nova-skill --path skills/publico")
        print("  inicializar_skill.py auxiliar-api --path skills/privado")
        print("  inicializar_skill.py skill-customizada --path /local/customizado")
        sys.exit(1)

    skill_name = sys.argv[1]
    path = sys.argv[3]

    print(f"🚀 Inicializando skill: {skill_name}")
    print(f"   Local: {path}")
    print()

    result = inicializar_skill(skill_name, path)

    if result:
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
