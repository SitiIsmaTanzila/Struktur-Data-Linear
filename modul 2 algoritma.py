# # #ARRAY PYTHON LIST              
# data = [10, 20, 30, 40]
# print(data[0]) #akses
# data.append(50) #tambah
# data.remove(20) #hapus

# # #LINKED LIST SEDERHANA
# class Node:
#     def __init__(self, data):
#         self.data  = data
#         self.next = None
# # #membuat Node
# n1 = Node(10)
# n2 = Node(20)

# n1.next = n2
# print(n1.data)
# print(n1.next.data)

# # #STACK
# # stack = []
# #push
# stack.append(10)
# stack.append(20)
# #pop
# stack.pop()
# print(stack)

# #QEUEU
# from collections import deque
# queue = deque()

# #enqueue
# queue.append(10)
# queue.append(20)

# #dequeue
# queue.popleft()

# print(queue)



#studi kasus
# kata = input ("Masukkan kata:")
# stack=[]
# for huruf in kata:
#     stack.append(huruf)

# hasil = ""
# while stack:
#     hasil += stack.pop()

# print("Kata dibalik:", hasil)

#Queue untuk Antrian Mahasiswa
# from collections import deque
# queue = deque()

# queue.append("A")
# queue.append("B")
# queue.append("C")
# print("antrian:", list(queue))

# queue.popleft()
# print("setelah dilayani:", list (queue))

#Linked List
# print("STUDI KASUS 3")
# class Node:
#     def __init__ (self, data):
#         self.data = data
#         self.next = None

# # buat node
# node1 = Node (40)
# node2 = Node (50)
# node3 = Node (60)

# # hubungkan
# node1.next = node2
# node2.next = node3





#MODUL 3 
# # traversal
# current = node1
# while current:
#     print(current.data)
#     current = current.next




# #TIDAK DILAPRAK
# # LIST
# # fruits = ['orange','apple','pear','banana','kiwi','apple','banana']
# # print(fruits.count('apple')) #2
# # print(fruits.count('tangerine')) #0

# # print(fruits.index('banana')) #3
# # print(fruits.index('banana',4)) #6

# # fruits.reverse()
# # print(fruits)

# # fruits.append('grape')
# # print(fruits)

# # fruits.sort() #menghapus elemen terahir
# # print(fruits)

# # print(fruits.pop()) # menampilkan yang dihapus
# # print(fruits) # list setelah pop

#TUPLE(sekumpulan data yang tidak bisa diubah) bisa memakai kurung atau tidak,,didalam tuple ada tuple lagi
# t = 1234, 54321, 'hello!'
# t[0]
# print(t)

# #TUPLE MAY BE NESTED
# u = t, (1, 2, 3, 4, 5)
# print(u)

# #TUPLES ARE AMMUTABLE: (dalam tuple bisa diisi dgn list)
# #t[0] = 88888
# #buy they can contain muttable objects
# v = ([1, 2, 3], [3, 2, 1])
# print(v)



#IMPLEMENTASI (sekumpulan data yang tdk berurutan dan tdk ada duplikatnnya)
#SET
# basket = {'apple', 'orange', 'apple', 'pear', 'orange', 'banana'}
# print("isi basket:",basket)

# #mengecek keanggotaan
# print('orange' in basket)
# print('crabgrass' in basket)

# #set dari dua kata (huruf unik) untuk menjabarkan per huruf
# a = set('abracadabra')
# b = set('alacazam')
# print("set a:",a)
# print("set b:",b)

# #operasi set
# print(a-b) #huruf di a yang tdk ada di b
# print(a | b) # irisan:cari huruf yg sama di a b,a digabung dgn b
# print(a & b) #irisan:cari huruf yang sma di a dan b
# print(a ^ b )# selisih simetris yg berbeda dri a dan b,,cari yg berbeda

#DIRCTIONARY (sekumpulan data dlm bntuk pasangan qi dan elqyu ,,,mengecek apakah qi ada 
# tel = {'jack': 4098,'sape':4139}
# tel['guido'] = 4127
# print(tel)

# print(tel['jack'])
# print(tel.get('irv'))

# del tel['sape']

# tel['irv'] = 4127
# print(tel)
# print(list(tel)) #dictionary diubah ke list,hanya nama
# print(sorted(tel))#diurutkan dri abjad
# print('guido' in tel)
# print('jack' not in tel)