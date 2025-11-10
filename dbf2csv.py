import os
import pandas as pd
from dbfread import DBF

output_dir = "./data/dbf_extraidos"
convertidos_dir = os.path.join(output_dir, "convertidos")
os.makedirs(convertidos_dir, exist_ok=True)

for f in os.listdir(output_dir):
    if f.lower().endswith(".dbf"):
        dbf_path = os.path.join(output_dir, f)
        table = DBF(dbf_path, encoding="latin1")
        df = pd.DataFrame(iter(table))
        
        df.to_csv(os.path.join(convertidos_dir, f.replace(".dbf", ".csv")), index=False)
        df.to_excel(os.path.join(convertidos_dir, f.replace(".dbf", ".xlsx")), index=False)
        print(f"✅ Convertido: {f}")

print("\n🎉 Conversão concluída! Arquivos salvos em:", convertidos_dir)
