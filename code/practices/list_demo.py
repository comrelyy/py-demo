from expression_node import Node

def calculate(nums):
    num_possible = list_result(nums)
    operator = ['+', '-', '*', '/']
    operator_possible = list_result(operator)
    good_expression = []
    for num in num_possible:
         for op in operator_possible:
              node = one_expression_tree(op, num)
              if call_tree(node) == 24:
                  good_expression.append(node)
              node = two_expression_tree(op, num)
              if call_tree(node) == 24:
                  good_expression.append(node)
    map(lambda node: print_expression_tree(node), good_expression)




def list_result(lst):
    ##print(lst)
    if not lst:
        return None
    if len(lst) == 1:
        return [lst]
    all_result = []
    for idx,vla in enumerate(lst):
     ## print(idx,vla)
      r = list_result(lst[0:idx] + lst[idx+1:])
      ##print(r)
      map(lambda x: x.append(vla), r)
      all_result.extend(r)

    return all_result

print("全排列的可能：")
print(list_result([2,3,4,6]))

def one_expression_tree(operators, operands):
        root_node = Node(operators[0])
        operator1 = Node(operators[1])
        operator2 = Node(operators[2])
        operand1 = Node(operands[0])
        operand2 = Node(operands[1])
        operand3 = Node(operands[2])
        operand4 = Node(operands[3])
        root_node.left = operator1
        root_node.right = operand1  
        operator1.left = operator2
        operator1.right = operand2
        operator2.left = operand3
        operator2.right = operand4
        return root_node
def two_expression_tree(operators, operands):
        root_node = Node(operators[0])
        operator1 = Node(operators[1])
        operator2 = Node(operators[2])
        operand1 = Node(operands[0])
        operand2 = Node(operands[1]) 
        operand3 = Node(operands[2])
        operand4 = Node(operands[3])
        root_node.left = operator1
        root_node.right = operator2
        operator1.left = operand1
        operator1.right = operand2
        operator2.left = operand3
        operator2.right = operand4