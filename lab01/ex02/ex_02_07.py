print("Nhập các dòng văn bản (Nhập 'done' để kết thúc):")
lines = []

while True:
    line = input()
    if line.lower() == 'done':
        break
    lines.append(line)

print("Bạn đã nhập các dòng sau khi biến thành chữ hoa:")
for line in lines:
    print(line.upper())
