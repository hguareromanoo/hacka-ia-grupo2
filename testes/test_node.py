import sys
import os
import asyncio

# 1. Ajuste de Caminho: Faz o Python olhar para a pasta anterior (raiz)
caminho_raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(caminho_raiz)

# Agora a importação funciona perfeitamente
from node_get_context import get_context

async def main():
    # 2. Simular o estado (payload) que vem da etapa anterior ou do frontend
    mock_state = {
        "org_name": "Loggi",
        "org_setor": "Logística e Entrega de Encomendas",
        "person_name": "João Silva",
        "person_position": "Diretor de Operações (COO)",
    }

    print("A iniciar o teste do nó get_context...\n")
    print(f"🏢 Empresa: {mock_state['org_name']} | Setor: {mock_state['org_setor']}")
    print(f"👤 Contato: {mock_state['person_name']} | Cargo: {mock_state['person_position']}")
    print("\nA aguardar a pesquisa da IA (isto pode demorar alguns segundos)...\n")
    
    # 3. Executar o nó isoladamente
    result = await get_context(mock_state)
    
    # 4. Imprimir o resultado gerado
    print("=== RESULTADO FINAL (Markdown) ===\n")
    print(result.get("company_context", "Falha ao obter o contexto."))
    print("\n==================================")

if __name__ == "__main__":
    asyncio.run(main())