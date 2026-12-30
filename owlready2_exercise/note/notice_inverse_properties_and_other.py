from owlready2 import *
#对于逆属性和属性[duix]的代码解释
onto = get_ontology("http://test.org/onto.owl")
with onto:
    class Drug(Thing): pass
    class ActivePrinciple(Thing): pass
    class has_for_active_principle(ObjectProperty):
        domain = [Drug]; range = [ActivePrinciple]
    class is_active_principle_of(ObjectProperty):
        domain = [ActivePrinciple]; range = [Drug]
        inverse_property = has_for_active_principle

d1 = onto.Drug("drug1")
p1 = onto.ActivePrinciple("paracetamol")
d1.has_for_active_principle.append(p1)

print("入边:", list(p1.get_inverse_properties()))
print("逆属性取值:", onto.is_active_principle_of[p1])