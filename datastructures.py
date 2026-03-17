#list data structures

#ordered
#indexed
#changeable/mutable


names=['Rachael','Tony','Ahadi']
names.append('liz')
names.insert(0,'mercy')

print(names)
names[0]='lucy'
print(f"my name is {names[0]}")


#tuples data structures

#ordered
#indexed
#unchangeable/immutable

country=('kenya','malawi','sudan')
print(country)
print(f'i was born in {country[2]}')

#set data structures
#unordered
#no index
cars={'mazda','toyota','Bmw'}
print(cars)

#dictionary data structures
#key value pair
#mutable
staff={'name':'joy','age':23,'salary':'ksh.250000/='}
print(f'Employee name is {staff['name']}')
print(f'employee age is {staff['age']}')