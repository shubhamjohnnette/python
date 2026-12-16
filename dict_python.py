data = {1:'shubham',2:'shikha',4:'amit'}

print(data[2])
print(data.get(3,'NOT FOUND'))
keys = ['shubham','shikha','amit']
values = ['java','kotlin','python']

mergedata = dict(zip(keys,values))
print(mergedata)
data["Monika"] = "C#"
print(data)

prog = {'js':'atom', 'cs':'VS','python':['pycharm','sublime'],'java': {'Java SE':'netbeans','Java EE':'Eclips'}}
print(prog['java']['Java EE'])