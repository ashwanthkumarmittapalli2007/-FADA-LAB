import csv, requests, json

data = [["ID","Name","Python","Java","Maths"],
        [1,"Ashu",85,90,88],
        [2,"Mani",70,75,80],
        [3,"Siddu",55,65,60]]

with open("students.csv","w",newline="") as f:
    csv.writer(f).writerows(data)

users = requests.get("https://jsonplaceholder.typicode.com/users").json()
result = []

with open("students.csv") as f:
    for r in csv.DictReader(f):
        t = int(r["Python"])+int(r["Java"])+int(r["Maths"])
        g = "A" if t>=250 else "B" if t>=200 else "C" if t>=150 else "D"
        result.append({"Name":r["Name"],"Total":t,"Grade":g,
                       "Email":users[int(r["ID"])-1]["email"]})

json.dump(result,open("result.json","w"),indent=4)
print(result)