class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for i in range(len(tokens)):
              ch=tokens[i]
              if ch not in ["+","-","*","/"]:
                   stack.append(tokens[i])
              else:
                b=int(stack.pop())
                a=int(stack.pop())
                
                match ch:
                    case '+':
                        stack.append(a+b)
                    case '-':
                        stack.append(a-b)
                    case '*':
                        stack.append(a*b)
                    case '/':
                      if (b!=0):
                        stack.append(int(a/b))
                      else:
                        stack.append(-1)
        return int(stack.pop())  #since they r asking to return in int , so we r type casting

                  
        