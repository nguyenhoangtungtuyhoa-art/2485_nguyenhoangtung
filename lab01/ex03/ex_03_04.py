def try_cap_phan_tu (tuple_data):
    fist_element = tuple_data[0]
    last_element = tuple_data[-1]
    return (fist_element, last_element)
input_list = eval( input("Nhập tuple, ví dụ 1,2,3): "))
fist, last = try_cap_phan_tu(input_list)
print("Phần tử đầu tiên:", fist)
print("Phần tử cuối cùng:", last)
