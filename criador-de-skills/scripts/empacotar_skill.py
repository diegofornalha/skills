#!/usr/bin/env python3
"""
Empacotador de Skills - Cria um arquivo zip distribuível de uma pasta de skill

Uso:
    python empacotar_skill.py <caminho/para/pasta-skill> [diretorio-saida]

Exemplo:
    python empacotar_skill.py skills/publico/minha-skill
    python empacotar_skill.py skills/publico/minha-skill ./dist
"""

import sys
import zipfile
from pathlib import Path
from validar_skill import validar_skill


def empacotar_skill(skill_path, output_dir=None):
    """
    Empacota uma pasta de skill em um arquivo zip.

    Args:
        skill_path: Caminho para a pasta da skill
        output_dir: Diretório de saída opcional para o arquivo zip (padrão é diretório atual)

    Returns:
        Caminho para o arquivo zip criado, ou None se erro
    """
    skill_path = Path(skill_path).resolve()

    # Validar que a pasta da skill existe
    if not skill_path.exists():
        print(f"❌ Erro: Pasta da skill não encontrada: {skill_path}")
        return None

    if not skill_path.is_dir():
        print(f"❌ Erro: Caminho não é um diretório: {skill_path}")
        return None

    # Validar que SKILL.md existe
    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        print(f"❌ Erro: SKILL.md não encontrado em {skill_path}")
        return None

    # Executar validação antes de empacotar
    print("🔍 Validando skill...")
    valido, mensagem = validar_skill(skill_path)
    if not valido:
        print(f"❌ Validação falhou: {mensagem}")
        print("   Por favor corrija os erros de validação antes de empacotar.")
        return None
    print(f"✅ {mensagem}\n")

    # Determinar local de saída
    skill_name = skill_path.name
    if output_dir:
        output_path = Path(output_dir).resolve()
        output_path.mkdir(parents=True, exist_ok=True)
    else:
        output_path = Path.cwd()

    zip_filename = output_path / f"{skill_name}.zip"

    # Criar o arquivo zip
    try:
        with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
            # Percorrer o diretório da skill
            for file_path in skill_path.rglob('*'):
                if file_path.is_file():
                    # Calcular o caminho relativo dentro do zip
                    arcname = file_path.relative_to(skill_path.parent)
                    zipf.write(file_path, arcname)
                    print(f"  Adicionado: {arcname}")

        print(f"\n✅ Skill empacotada com sucesso em: {zip_filename}")
        return zip_filename

    except Exception as e:
        print(f"❌ Erro ao criar arquivo zip: {e}")
        return None


def main():
    if len(sys.argv) < 2:
        print("Uso: python empacotar_skill.py <caminho/para/pasta-skill> [diretorio-saida]")
        print("\nExemplo:")
        print("  python empacotar_skill.py skills/publico/minha-skill")
        print("  python empacotar_skill.py skills/publico/minha-skill ./dist")
        sys.exit(1)

    skill_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else None

    print(f"📦 Empacotando skill: {skill_path}")
    if output_dir:
        print(f"   Diretório de saída: {output_dir}")
    print()

    result = empacotar_skill(skill_path, output_dir)

    if result:
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
