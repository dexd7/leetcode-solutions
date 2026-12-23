class Solution:
    def calculate(self, s: str) -> int:
        i = 0
        prev_num = cur_result = cur_num = 0
        cur_op = "+" #starting with plus to add first digit.
        while i<len(s):
            if s[i].isdigit():
                while i<len(s) and s[i].isdigit():
                    cur_num = 10*cur_num+int(s[i])
                    i+=1
                i-=1 #because i will be offset by one in last iteration of while loop.
                if cur_op == "+":
                    cur_result += cur_num
                    prev = cur_num
                elif cur_op == "-":
                    cur_result -= cur_num
                    prev = -cur_num #adjusted for future reversals
                elif cur_op == "*":
                    #reverse prev op
                    cur_result -= prev
                    cur_result += prev*cur_num

                    prev *= cur_num
                elif cur_op == "/":
                    #reverse prev op
                    cur_result -= prev
                    cur_result += int(prev/cur_num)

                    prev = int(prev/cur_num)
            elif s[i] != " ":
                cur_op = s[i]
                cur_num = 0
            i+=1
        return cur_result
