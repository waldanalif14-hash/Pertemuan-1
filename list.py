list_kosong = []
list_buah = ['pisang','Nanas','Melon','Durian']
list_nilai = [80,70,60,50]
list_jawaban = [150,33.33, 'Presiden Soekarno', False]
print ('list_kosong:', list_kosong)
print ('list_buah:', list_buah)
print ('list_nilai:', list_nilai)
print ('list_jawaban:', list_jawaban)

print(list_buah[0:1])
print(list_buah[0:2])
print(list_buah[1:3])
print(list_buah[0:-1])
print(list_buah[-1:-3])
print(list_buah[-1:3])
print(list_buah[-3:-1])

#ubah data list pertama
list_buah[0] = 'Jeruk'
print (list_buah)

# ubah data list terakhir
list_buah[-1] = 'Mangga'
print(list_buah)

# ubah data dalam range
list_buah[1:3] = ['Naga','Pepaya']
print(list_buah)

# tambah data di belakang list
list_buah.append('Sirsak')
print(list_buah)

# tambah data di awal
list_buah.insert(0,'Jambu')
print(list_buah)

#tambah data di indek man pun dalam list
list_buah.insert(2,'Manggis')
print(list_buah)