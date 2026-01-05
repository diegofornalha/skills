#!/usr/bin/env python3
"""
Script de validação rápida para skills - versão mínima
"""

import sys
import os
import re
from pathlib import Path


def validar_skill(skill_path):
    """Validação básica de uma skill"""
    skill_path = Path(skill_path)

    # Verificar se SKILL.md existe
    skill_md = skill_path / 'SKILL.md'
    if not skill_md.exists():
        return False, "SKILL.md não encontrado"

    # Ler e validar frontmatter
    content = skill_md.read_text()
    if not content.startswith('---'):
        return False, "Nenhum frontmatter YAML encontrado"

    # Extrair frontmatter
    match = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
    if not match:
        return False, "Formato de frontmatter inválido"

    frontmatter = match.group(1)

    # Verificar campos obrigatórios
    if 'name:' not in frontmatter:
        return False, "Campo 'name' ausente no frontmatter"
    if 'description:' not in frontmatter:
        return False, "Campo 'description' ausente no frontmatter"

    # Extrair nome para validação
    name_match = re.search(r'name:\s*(.+)', frontmatter)
    if name_match:
        name = name_match.group(1).strip()
        # Verificar convenção de nomenclatura (hyphen-case: minúsculas com hífens)
        if not re.match(r'^[a-z0-9-]+$', name):
            return False, f"Nome '{name}' deve ser hyphen-case (apenas letras minúsculas, dígitos e hífens)"
        if name.startswith('-') or name.endswith('-') or '--' in name:
            return False, f"Nome '{name}' não pode começar/terminar com hífen ou conter hífens consecutivos"

    # Extrair e validar descrição
    desc_match = re.search(r'description:\s*(.+)', frontmatter)
    if desc_match:
        description = desc_match.group(1).strip()
        # Verificar colchetes angulares
        if '<' in description or '>' in description:
            return False, "Descrição não pode conter colchetes angulares (< ou >)"

    return True, "Skill é válida!"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python validar_skill.py <diretorio_da_skill>")
        sys.exit(1)

    valido, mensagem = validar_skill(sys.argv[1])
    print(mensagem)
    sys.exit(0 if valido else 1)
