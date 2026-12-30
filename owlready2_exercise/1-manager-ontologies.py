from owlready2 import get_ontology

path = 'file:///C:/Users/yourname/Desktop/data.owl'

onto = get_ontology("http://www.lesfleursdunormal.fr/static/_downloads/pizza_onto.owl").load()

print(onto.Pizza)

print(onto.search(iri = "*Topping"))
print(onto.search(has_topping = "*"))#查找有Has_topping属性的实体
print(onto.search_one(label = "my label"))
print(onto.search_one(is_a = onto.Pizza))