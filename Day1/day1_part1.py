with open ("input","r") as file:
    input = (file.read()).split()

dict = {}

for i in input :
    if i in dict:
        dict[i] += 1
    else:
        dict[i] = 1

#dict.get -> valeur associé à une clé
def top_3(dict):
    top = sorted(dict, key=dict.get, reverse=True)[:3]
    print(top)
    top = [int(x) for x in top]
    print(f"The 3 most frequent ids are : {top[0]} {top[1]} and {top[2]} !")
    return top[0]*top[1]*top[2]

print(f"Result : {top_3(dict)}")