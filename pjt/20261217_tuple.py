a_tuple = (1, 2, 3, "hello")
print("메롱", a_tuple)


print(type(a_tuple))

b_tuple = 2, 3, 4, "hello"
print("b_table:",b_tuple)
print(type(b_tuple))

#튜플 인덱싱 및 슬라이싱
print("b_tuple[0]:",b_tuple[0])
print("b_tuple[:2]:",b_tuple[0:3])

#튜플값 변경, 에러 : 튜플은 값을 바꿀 수 없다. 
#b_tuple[0] = 10
