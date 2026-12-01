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
    bot = sorted(dict, key=dict.get, reverse=False)[:3]
    top = [int(x) for x in top]
    bot = [int(x) for x in bot]
    return (top[0]*top[1]*top[2],bot[0]*bot[1]*bot[2])

top = top_3(dict)[0]
bot = top_3(dict)[1]

print(f"Result :\ntop -> {top}\nbot -> {bot} ")