print ('Program Kasir Sederhana')

HargaMinuman={'Aqua':5000,'Cleo':6000,'LeMinerale':9000}
HargaMakanan={'Burger':15000,'Hot Dog':10000}

print('=================Daftar Menu===================')

print ('Makanan:')
print ('Burger---------------Rp 15,000')
print ('Hot Dog--------------Rp 10,000')
print ('Minuman:')
print ('Aqua-----------------Rp 5,000')
print ('Cleo-----------------Rp 6,000')
print ('Leminerale-----------Rp 9,000')

print ('==============================================')

aqua=HargaMinuman['Aqua']
cleo=HargaMinuman['Cleo']
lemineral=HargaMinuman['LeMinerale']
burger=HargaMakanan['Burger']
hotdog=HargaMakanan['Hot Dog']

ListHarga=[]

print ('\n')

while True:
    x=(input ('Silahkan input barang: '))
    if x=='aqua':
        ListHarga.append(aqua)
        print (x,ListHarga)
    elif x=='cleo':
        ListHarga.append(cleo)
        print (x,ListHarga)
    elif x=='leminerale':
        ListHarga.append(lemineral)
        print (x,ListHarga)
    elif x=='burger':
        ListHarga.append(burger)
        print (x,ListHarga)
    elif x=='hotdog':
        ListHarga.append(hotdog)
        print (x,ListHarga)
    elif x=='selesai' or x=='ok':
        print (ListHarga)
        break
    elif x=='salah':
        ListHarga.clear()
        print(ListHarga)
    else:
        print ('Maaf Silahkan Ulangi lagi')

print (f'Total Belanja: {sum(ListHarga)}')

while True:
    try:
        y=int(input ('Silahkan Masukkan Pembayaran: '))
    except ValueError:
        print ('Tidak Valid, Mohon Coba Lagi')
    else:
        break

kembalian=y-sum(ListHarga)
print ('\n')

print ('================= Struk Belanja ===================')
print (f'Total Biaya: {sum(ListHarga)}')
print (f'Pembayaran: {y}')
print (f'Kembalian: {kembalian}')