from owlready2 import *

# 加载/创建本体
onto = get_ontology("http://test.org/onto.owl")

with onto:
    # 2. 定义类
    class Drug(Thing):
        pass

    # 1. 先正式定义属性（这里按数据属性举例，因为你赋值的是数字）
    class has_for_active_principle(DatatypeProperty):
        domain = [Drug]  # 定义域：该属性用于 Drug 类
        range = [int]     # 值域：整数类型



    class DrugAssociation(Drug):
        """药物组合类，继承自 Drug"""
        pass

# 测试类相关输出
print(Drug.iri)
print(DrugAssociation.is_a)
print(Drug.subclasses())
print(DrugAssociation.ancestors())
print(Drug.descendants())

# 创建个体
my_drug = Drug("my_drug")
print(my_drug.name)

unamed_drug = Drug()
print(unamed_drug.name)

# 创建个体并赋值属性
my_drug2 = Drug("my_drug2", has_for_active_principle = [1])

# 遍历所有 Drug 个体
for i in Drug.instances():
    print(i)

# 验证同一个体（多次调用同名个体不会重复创建）
assert Drug("my_drug3") is Drug("my_drug3")

# 直接访问属性（个体自己直接赋值的）
print(onto.my_drug2.has_for_active_principle)

# 间接访问属性（继承链汇总，属性已正式定义，现在可以正常使用）
print(onto.my_drug2.INDIRECT_has_for_active_principle)
