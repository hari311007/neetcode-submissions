class Solution:

  

    def isValid(self, s: str) -> bool:
        stack=[]
        top=-1
        flag=1
        for ch in s:
            if (ch=='('or ch=='[' or ch=='{'):
                stack.append(ch)
                top+=1
            if (ch==')' or ch==']' or ch=='}'):
                if top==-1:
                    return False
                val=stack.pop()
                top-=1
                if(ch=='}' and val!='{'):
                    flag=0
                if(ch==')' and val!='('):
                    flag=0
                if(ch==']' and val!='['):
                    flag=0
        if(top!=-1):
            return False
        if(flag==0):
            return False
        else:
            return True
        
        