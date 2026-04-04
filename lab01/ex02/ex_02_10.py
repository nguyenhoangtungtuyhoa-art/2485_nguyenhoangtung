def dao_nguoc(s):
    return s[::-1]
input_str = input("Nhập chuỗi cần đảo ngược: ")
print("Chuỗi sau khi đảo ngược là:", dao_nguoc(input_str))