import readdbc
import os
from pathlib import Path

# Pasta com os arquivos .dbc e a pasta de saída
data_dir = "./data"
output_dir = "./data/dbf_extraidos"

# Cria o diretório de saída se não existir
os.makedirs(output_dir, exist_ok=True)

# Lista todos os arquivos .dbc na pasta data
dbc_files = list(Path(data_dir).glob("*.dbc"))

if not dbc_files:
    print("❌ Nenhum arquivo .dbc encontrado na pasta data/")
else:
    print(f"📂 Encontrados {len(dbc_files)} arquivo(s) .dbc")
    
    for dbc_file in dbc_files:
        try:
            print(f"\n🔄 Processando: {dbc_file.name}")
            # Define o caminho de saída do arquivo .dbf
            output_file = os.path.join(output_dir, dbc_file.stem + ".dbf")
            readdbc.dbc2dbf(str(dbc_file), output_file)
            print(f"✅ {dbc_file.name} extraído com sucesso!")
        except Exception as e:
            print(f"❌ Erro ao processar {dbc_file.name}: {e}")
    
    print(f"\n✅ Extração concluída! Arquivos .dbf salvos em: {output_dir}")
