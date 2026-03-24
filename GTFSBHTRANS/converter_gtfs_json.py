import csv
import json
import os

# pasta onde estão os arquivos GTFS
pasta = r"E:\Trabalho Mobile\GTFSBHTRANS"

for arquivo in os.listdir(pasta):
    if arquivo.endswith(".txt"):
        caminho_txt = os.path.join(pasta, arquivo)
        caminho_json = os.path.join(pasta, arquivo.replace(".txt", ".json"))

        dados = []

        with open(caminho_txt, encoding="utf-8") as f:
            leitor = csv.DictReader(f)
            for linha in leitor:
                dados.append(linha)

        with open(caminho_json, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)

        print(f"{arquivo} convertido para JSON")

print("Conversão finalizada!")