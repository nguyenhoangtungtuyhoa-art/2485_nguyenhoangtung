def dao_nguoc(s):
    return s[::-1]

input_list = input("Nhập danh sách các chuỗi, cách nhau bằng dấu phẩy: ")
strings = input_list.split(',')
numerbs = list(map(int,input_list.split(',')))
list_dao_nguoc = dao_nguoc(numerbs) 
print("Danh sách sau khi đảo ngược là:", list_dao_nguoc)
