import DownloadArq

num_downloads = 0

print("========================================================")

choice = str(input("\nBaixar arquivo? s/n ")).lower()
while choice == "s":
                                                #aqui se ja tiver um arquivo com o mesmo nome e extensao nao baixa denoovo
    destino = str(input("\nDIRETORIO DESTINO: "))     # C:\Users\Aluno\Documents\Pull python\\img1.jpg
    url = str(input("\nURL: "))   # https://en8.movietop.cc/comics/pic9/19/83/1839/FairyTail2502305.webp?acc=Z1I8lnPv_5A3H_boK76csg&exp=1755162530
                                    #url do arquivo como: "abrir em .... uma nova guia" com apenas o arquivo!
    DownloadArq.baixar_arquivo(url, destino)

    choice = str(input("\nBaixar arquivo? s/n ")).lower()