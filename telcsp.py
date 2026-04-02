districts = ['Adilabad','Bhadradri','Hyderabad','Jagtial','Jangaon','Jayashankar','Jogulamba','Kamareddy','Karimnagar','Khammam','Mahabubabad','Mahabubnagar','Mancherial','Medak','Medchal','Nagarkurnool','Nalgonda','Nirmal','Nizamabad','Peddapalli','Rajanna','Rangareddy','Sangareddy','Siddipet','Suryapet','Vikarabad','Wanaparthy','WarangalR','WarangalU','Yadadri']

neighbors = {d: [] for d in districts}

neighbors['Hyderabad'] = ['Rangareddy','Medchal']
neighbors['Rangareddy'] = ['Hyderabad','Vikarabad','Mahabubnagar']
neighbors['WarangalU'] = ['WarangalR','Jangaon']
neighbors['Nalgonda'] = ['Suryapet','Yadadri']
neighbors['Karimnagar'] = ['Peddapalli','Jagtial']

colors = ['Red','Green','Blue','Yellow']

assignment = {}

def is_valid(d, c):
    for n in neighbors[d]:
        if n in assignment and assignment[n] == c:
            return False
    return True

def solve(i=0):
    if i == len(districts):
        return True
    
    d = districts[i]
    
    for c in colors:
        if is_valid(d, c):
            assignment[d] = c
            if solve(i+1):
                return True
            del assignment[d]
    
    return False

solve()
print(assignment)
