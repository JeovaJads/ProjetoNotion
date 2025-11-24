from arquivos.extrair import processar_zip_mais_novo
# from arquivos.exportar import export_notion_csv
from arquivos.importar import import_csv

if __name__ == "__main__":
    # export_notion_csv()
    processar_zip_mais_novo("downloads")
    import_csv()
