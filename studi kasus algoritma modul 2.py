# list_angka = []
# maximum_angka = []
# jumlah_angka = int(input("masukkan jumlah angka: "))

# for i in range(jumlah_angka):
#     nilai_angka = int(input(f"masukkan angka-{i+1}: "))
#     list_angka.append(nilai_angka)

# maxs = max(list_angka)
# maximum_angka.append(max)

# print("List awal:", list_angka)
# print("nilai maksimum: ", maxs)\


# n = int(input("Masukkan angka : "))
# if n <= 1:
#     print("Tidak ada bilangan prima")
# else:
#     prima = []
#     for i in range(2, n + 1):
#         bil_prima = True
#         for j in range(2, int(i ** 0.5) + 1):
#             if i % j == 0:
#                 bil_prima = False
#                 break
#         if bil_prima:
#             prima.append(i)
#     print("Bilangan prima dari 2 sampai", n, "adalah:", prima)

#     print("====="*5)

# A = [4, 12, 7, 15, 9]
# max_val = A[0]
# for i in range(1, len(A)):
#  if A[i] > max_val:
#         max_val = A[i] # Update nilai maksimum jika kondisi terpenuhi
# print("Nilai maksimum dalam array adalah:", max_val)
# batas_atas = int(input("Masukkan batas angka (N): "))
# list_prima = []
# for num in range(2, batas_atas + 1):
#  is_prime = True
 
#  for i in range(2, num):
#     if num % i == 0:
#         is_prime = False
#  break # Jika bisa dibagi, langsung berhenti mengecek
 
#  if is_prime:
#      list_prima.append(num)
# print(f"List Bilangan Prima hingga {batas_atas}: {list_prima}")

# n = int(input("Masukkan angka : "))
# if n <= 1:
#     print("Tidak ada bilangan prima")
# else:
#     prima = []
#     for i in range(2, n + 1):
#         bil_prima = True
#         for j in range(2, int(i ** 0.5) + 1):
#             if i % j == 0:
#                 bil_prima = False
#                 break
#         if bil_prima:
#             prima.append(i)
#     print("Bilangan prima dari 2 sampai", n, "adalah:", prima)

#     print("====="*5)

#kompleksitas mulai dihitung dari menentukan bilang terbesar dari 3 angka

# batas_atas = int(input("Masukkan batas angka (N): "))

# list_prima = []



# for num in range(2, batas_atas + 1):
#     is_prime = True



#     for i in range(2, num):
#         if num % i == 0:
#          is_prime = False
#         break # Jika bisa dibagi, langsung berhenti mengecek

#     if is_prime:
#         list_prima.append(num)



# print(f"List Bilangan Prima hingga {batas_atas}: {list_prima}")