#!/usr/bin/env python3
"""
Script para importar perguntas do banco-perguntas.json para o Supabase.

Uso:
    python3 importar-supabase.py

Requisitos:
    pip install supabase

Configuração:
    Defina as variáveis de ambiente:
    - SUPABASE_URL
    - SUPABASE_KEY
"""

import json
import os
from typing import List, Dict, Any

try:
    from supabase import create_client, Client
except ImportError:
    print("❌ Erro: Instale o cliente Supabase")
    print("   pip install supabase")
    exit(1)


def carregar_perguntas(arquivo: str = "banco-perguntas.json") -> List[Dict[str, Any]]:
    """Carrega perguntas do arquivo JSON."""
    with open(arquivo, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data['perguntas']


def conectar_supabase() -> Client:
    """Cria conexão com Supabase."""
    url = os.environ.get("SUPABASE_URL")
    key = os.environ.get("SUPABASE_KEY")

    if not url or not key:
        print("❌ Erro: Configure as variáveis de ambiente:")
        print("   export SUPABASE_URL='sua-url'")
        print("   export SUPABASE_KEY='sua-chave'")
        exit(1)

    return create_client(url, key)


def importar_perguntas(supabase: Client, perguntas: List[Dict]) -> None:
    """Importa perguntas para a tabela 'perguntas' no Supabase."""

    print("=" * 60)
    print("📥 IMPORTANDO PERGUNTAS PARA SUPABASE")
    print("=" * 60)
    print()

    sucessos = 0
    erros = []

    for i, pergunta in enumerate(perguntas, 1):
        try:
            # INSERT direto - formato já está compatível!
            response = supabase.table('perguntas').insert(pergunta).execute()

            sucessos += 1
            print(f"✅ Pergunta #{i} importada: {pergunta['texto'][:50]}...")

        except Exception as e:
            erro = f"Pergunta #{i}: {str(e)}"
            erros.append(erro)
            print(f"❌ {erro}")

    print()
    print("=" * 60)
    print("📊 RESULTADO DA IMPORTAÇÃO")
    print("=" * 60)
    print(f"✅ Sucessos: {sucessos}/{len(perguntas)}")
    print(f"❌ Erros: {len(erros)}")

    if erros:
        print("\nErros detalhados:")
        for erro in erros:
            print(f"  - {erro}")
    else:
        print("\n🎉 TODAS AS PERGUNTAS FORAM IMPORTADAS COM SUCESSO!")


def main():
    """Função principal."""

    print("🚀 Iniciando importação...")
    print()

    # 1. Carregar perguntas
    print("📂 Carregando perguntas do JSON...")
    perguntas = carregar_perguntas()
    print(f"   ✅ {len(perguntas)} perguntas carregadas")
    print()

    # 2. Conectar ao Supabase
    print("🔌 Conectando ao Supabase...")
    supabase = conectar_supabase()
    print("   ✅ Conectado")
    print()

    # 3. Importar
    importar_perguntas(supabase, perguntas)


if __name__ == "__main__":
    main()
