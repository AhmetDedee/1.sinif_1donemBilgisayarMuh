# # kelime="Merhaba"
# # sayac=0
# # for i in kelime:                     Hocanın çözüm
# #     sayac+=1
# # print(sayac)
# ########################
# # kelime="Merhaba"
# # yer=0
# # while kelime[yer:] != "":           Hocanın çözüm
# #     yer+=1
# # print(yer)
# #################################
# # metin="Merhaba"
# # ters=[]
# # for i in metin:
# #     ters+=i                         Ters yazma benim çözüm
# # bilestirme="".join(ters)
# # print(ters[::-1])
# # print(bilestirme[::-1])
# ###############################
# # kelime="kırk kırk kiremit kırıldı"
# # sayac=0
# # for i in kelime:
# #     if i == "k":                   Hocanın çözüm
# #         sayac+=1 
# # print(sayac)
# #####################################
# # kelime="Ankara Kalesi"
# # sayi=0
# # while kelime[sayi:] != "i":                         Hocanın çözüm
# #     sayi+=1
# # print(sayi)
# ###########################################
# # kelime="kalem"
# # birlesmis=[]
# # for i in kelime:
# #     birlesmis+=str(i)                              Kendi çözümüm
# #     duzenli="".join(birlesmis)
# #     print(duzenli)
# ###########################################
# # fis="Sipariş No: A12-B7"
# # for i in fis:
# #     if i.isdigit()==True:                          Kendi çözümüm
# #         print(i,end="")
# ##############################################
# #fis="Sipariş NO: A12-B7"
# #duzenli=""
# #for i in fis:
# #   if i == 
# #############################################
# # kelime="Merhaba,nasılsın? İyiyim!"
# # isaretler=".,!?"                                       Hocanın Çözüm
# # temiz=""                                              boşluk ile düzenleme özelliği
# # for i in kelime:                                           
# #     if i not in isaretler:
# #         temiz += i
# # print(temiz)
# ###################################################
# adet=int(input("Kaç adet sayı gireceksiniz:"))
# liste=[]
# for i in range(adet):
#     sayi=int(input(f"Lütfen {i+1}.sayıyı giriniz: "))
#     liste.append(sayi)
# print(liste)