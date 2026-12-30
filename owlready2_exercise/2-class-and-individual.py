from owlready2 import *

onto = get_ontology("http://test.org/onto.owl")

class Drug(Thing):
    namespace = onto
    #The namespace Class attribute is used to build the full IRI of the Class,
    # and can be an ontology or a namespace (see Namespaces).

onto = get_ontology("http://test.org/onto.owl")

with onto:
    class Drug(Thing):
        pass

print(Drug.iri)

class DrugAssociation(Drug): # A drug associating several active principles
    pass

print(DrugAssociation.is_a)#is_a表示当前类的父类

print(Drug.subclasses())#打印所有子类

print(DrugAssociation.ancestors())#所有祖先
print(Drug.descendants())#所有子孙

my_drug = Drug("my_drug")
print(my_drug.name)

unamed_drug = Drug()#没有名称的对象
print(unamed_drug.name)

my_drug = Drug("my_drug2", namespace = onto, has_for_active_principle = [1])
#调用构造方法的同时定义一些属性,但是这个属性是附在对象上，类内部没有，所以后面的代码会报错

for i in Drug.instances():#instances()函数返回迭代器
    print(i)

'''Multiple calls with the individual name and namespace will returns the same individual
 (without creating a dupplicate), and update the individual if property values are given.'''
assert Drug("my_drug3") is Drug("my_drug3")#这里new了两个对象，断言是一个对象
#print(onto.my_drug2.has_for_active_principle)#这个调取my_drug必须是name属性
#print(onto.my_drug2.INDIRECT_has_for_active_principle) 这里报错，先注释

print(onto.drug1.get_properties())

for prop in onto.drug1.get_properties():
    for value in prop[onto.drug_1]:
        print(".%s == %s" % (prop.python_name, value))
'''Property[individual] 这种下标访问方式，返回的始终是一个 Python 列表，列表里装着该个体通过这个属性关联到的全部取值；没有取值时就是空列表 []'''

print(onto.drug1.get_inverse_properties())#取到用属性指向drug1的所有属性

print('Mutli-Class Individuals')
class BloodBasedProduct(Thing):
    namespace = onto

a_blood_based_drug = Drug()
a_blood_based_drug.is_a.append(BloodBasedProduct)
print(Drug.is_a)#类的is_a属性
print(a_blood_based_drug.is_a)#对象的is_a属性

destroy_entity(individual)#消除某个对象