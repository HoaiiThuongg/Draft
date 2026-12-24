from product import analyze
from architect import design
from developer import implement
from quality import check

intent = input("Bạn muốn xây gì? ")

requirements = analyze(intent)
print(requirements)

architecture = design(requirements)
print(architecture)

if input("Duyệt tài liệu? (y/n): ") != "y":
    print("Quay lại sửa tài liệu")
    exit()

code = implement(architecture)
result = check(code)

print(result)